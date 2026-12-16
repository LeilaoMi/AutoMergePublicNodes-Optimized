"""
节点解析器 - 全协议支持
支持: vmess, vless, trojan, ss, ssr, hysteria, hysteria2, tuic, anytls, socks5, http
所有节点统一输出为 sing-box outbound 格式（Karing 兼容）
"""
from __future__ import annotations

import base64
import json
import logging
import re
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse

import yaml

# ============================================================
# 工具函数
# ============================================================

def b64decode(s: str) -> str:
    """容错的 base64 解码"""
    s = s.strip().replace("-", "+").replace("_", "/")
    pad = (-len(s)) % 4
    s = s + "=" * pad
    try:
        return base64.b64decode(s).decode("utf-8", errors="replace")
    except Exception:
        return ""


def is_b64(s: str) -> bool:
    s = s.strip()
    if len(s) < 16:
        return False
    if not re.fullmatch(r"[A-Za-z0-9+/=\-_\s]+", s):
        return False
    decoded = b64decode(s)
    return "://" in decoded or "proxies:" in decoded


# ============================================================
# 统一节点模型 (sing-box outbound 格式)
# ============================================================

logger = logging.getLogger(__name__)


@dataclass
class Node:
    """统一节点格式 (sing-box outbound)"""
    type: str                  # 协议类型
    tag: str                   # 节点名称
    server: str                # 服务器地址
    server_port: int           # 端口
    raw: dict[str, Any] = field(default_factory=dict)  # sing-box 完整 outbound

    def fingerprint(self) -> str:
        """节点指纹（用于去重）"""
        return f"{self.type}|{self.server}|{self.server_port}|{self._key()}"

    def _key(self) -> str:
        r = self.raw
        if self.type in ("vmess", "vless"):
            return r.get("uuid", "")
        if self.type in ("trojan", "shadowsocks", "hysteria", "hysteria2", "tuic"):
            return r.get("password", "") or r.get("uuid", "")
        if self.type == "anytls":
            return r.get("password", "")
        if self.type == "ssr":
            return r.get("password", "")
        if self.type in ("socks", "http"):
            # socks/http 可能带认证，username+password 组合区分
            u = r.get("username", "")
            p = r.get("password", "")
            return f"{u}:{p}" if (u or p) else ""
        return ""

    def to_singbox(self) -> dict[str, Any]:
        out = dict(self.raw)
        if isinstance(out.get("tls"), dict):
            out["tls"] = dict(out["tls"])
        out["type"] = self.type
        out["tag"] = self.tag
        out["server"] = self.server
        out["server_port"] = int(self.server_port)
        return out


class ParseError(Exception):
    pass


# ============================================================
# 边界校验：只接受客户端可加载的协议参数
# ============================================================

VMESS_SECURITY_METHODS = frozenset({"auto", "none", "zero", "aes-128-gcm", "chacha20-poly1305"})
VLESS_FLOW_ALIASES = {
    "xtls-rprx-vision": "xtls-rprx-vision",
    # mihomo 支持但 sing-box 只认 xtls-rprx-vision，统一收窄到两者都接受的取值
    "xtls-rprx-vision-udp443": "xtls-rprx-vision",
}
SS_METHODS = frozenset({
    "aes-128-gcm", "aes-192-gcm", "aes-256-gcm",
    "aes-128-cfb", "aes-192-cfb", "aes-256-cfb",
    "aes-128-ctr", "aes-192-ctr", "aes-256-ctr",
    "rc4-md5", "chacha20-ietf", "chacha20-ietf-poly1305",
    "xchacha20", "xchacha20-ietf-poly1305",
    "2022-blake3-aes-128-gcm", "2022-blake3-aes-256-gcm", "2022-blake3-chacha20-poly1305",
    "none",
})
_SS_2022_KEY_BYTES = {
    "2022-blake3-aes-128-gcm": 16,
    "2022-blake3-aes-256-gcm": 32,
    "2022-blake3-chacha20-poly1305": 32,
}
DEFAULT_REALITY_FINGERPRINT = "chrome"
VALID_UTLS_FINGERPRINTS = frozenset({
    "chrome", "firefox", "edge", "safari", "360", "qq",
    "ios", "android", "random", "randomized",
})


def _query_true(query: dict[str, list[str]], *keys: str) -> bool:
    for key in keys:
        values = query.get(key)
        if values and str(values[0]).strip().lower() in ("1", "true", "yes", "on"):
            return True
    return False


def _strict_bool(value: Any) -> bool:
    """只把真正的布尔 True 或明确的真值字符串当作开启；"0"/"false" 等一律关闭。"""
    if value is True:
        return True
    if isinstance(value, str):
        return value.strip().lower() in ("1", "true", "yes", "on")
    return False


def _parse_port(value: Any) -> int | None:
    """严格端口解析：拒绝 bool、非整数 float 和非法字符串，只接受 1..65535。"""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, int):
        port = value
    elif isinstance(value, float):
        if not value.is_integer():
            return None
        port = int(value)
    elif isinstance(value, str) and value.strip().isdigit():
        port = int(value.strip())
    else:
        return None
    return port if 1 <= port <= 65535 else None


def header_host(headers: Any) -> str:
    if not isinstance(headers, dict):
        return ""
    for key in ("Host", "host", "HOST"):
        value = headers.get(key)
        if isinstance(value, list) and value:
            return str(value[0])
        if value:
            return str(value)
    return ""


def _header_hosts(headers: Any) -> list[str]:
    if not isinstance(headers, dict):
        return []
    for key in ("Host", "host", "HOST"):
        value = headers.get(key)
        if isinstance(value, list):
            return [str(item) for item in value if item not in (None, "")]
        if value:
            return [str(value)]
    return []


def _host_list(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item) for item in value if item not in (None, "")]
    if isinstance(value, str) and value:
        return [value]
    return []


def _split_hosts(raw: str, fallback: str) -> list[str]:
    hosts = [part.strip() for part in str(raw or "").split(",") if part.strip()]
    return hosts or [fallback]


def _uri_transport(query: dict[str, list[str]], net: str, fallback_host: str) -> dict[str, Any] | None:
    if net == "ws":
        host_val = query.get("host", [""])[0]
        return {
            "type": "ws",
            "path": query.get("path", ["/"])[0],
            "headers": {"Host": host_val} if host_val else {},
        }
    if net == "grpc":
        return {"type": "grpc", "service_name": query.get("serviceName", [""])[0]}
    if net == "http":
        # URI type=http 对应 V2Ray HTTP/2，与 Clash h2-opts 同义
        hosts = _split_hosts(query.get("host", [fallback_host])[0], fallback_host)
        return {"type": "h2", "host": hosts, "path": query.get("path", ["/"])[0]}
    if net == "httpupgrade":
        host_val = query.get("host", [""])[0]
        transport: dict[str, Any] = {"type": "httpupgrade", "path": query.get("path", ["/"])[0]}
        if host_val:
            transport["host"] = host_val
        return transport
    return None


def _clash_transport_from(proxy: dict[str, Any], net: str) -> dict[str, Any] | None:
    if net == "ws":
        ws = proxy.get("ws-opts", {}) or {}
        path = ws.get("path", "/") or "/"
        headers = ws.get("headers", {}) or {}
        if not isinstance(headers, dict):
            headers = {}
        if ws.get("v2ray-http-upgrade"):
            host = header_host(headers)
            transport: dict[str, Any] = {"type": "httpupgrade", "path": str(path)}
            if host:
                transport["host"] = host
            return transport
        return {"type": "ws", "path": str(path), "headers": headers}
    if net == "httpupgrade":
        opts = proxy.get("httpupgrade-opts") or proxy.get("ws-opts") or {}
        if not isinstance(opts, dict):
            opts = {}
        path = opts.get("path", "/") or "/"
        host = str(opts.get("host") or "") or header_host(opts.get("headers"))
        transport = {"type": "httpupgrade", "path": str(path)}
        if host:
            transport["host"] = host
        return transport
    if net == "grpc":
        g = proxy.get("grpc-opts", {}) or {}
        return {"type": "grpc", "service_name": g.get("grpc-service-name", "")}
    if net == "h2":
        h2 = proxy.get("h2-opts", {}) or {}
        path = h2.get("path", "/")
        if isinstance(path, list):
            path = path[0] if path else "/"
        return {"type": "h2", "path": str(path or "/"), "host": _host_list(h2.get("host"))}
    if net == "http":
        ho = proxy.get("http-opts", {}) or {}
        path = ho.get("path", "/")
        if isinstance(path, list):
            path = path[0] if path else "/"
        headers = ho.get("headers") if isinstance(ho.get("headers"), dict) else {}
        hosts = _host_list(ho.get("host")) or _header_hosts(headers)
        transport = {"type": "http", "path": str(path or "/"), "host": hosts}
        if ho.get("method"):
            transport["method"] = str(ho["method"])
        if headers:
            transport["headers"] = dict(headers)
        return transport
    return None


def _valid_2022_key(method: str, password: str) -> bool:
    need = _SS_2022_KEY_BYTES[method]
    for part in password.split(":"):
        try:
            if len(base64.b64decode(part, validate=True)) != need:
                return False
        except Exception:
            return False
    return True


def _valid_reality_public_key(value: Any) -> bool:
    if not isinstance(value, str) or not value:
        return False
    try:
        padded = value.replace("-", "+").replace("_", "/") + "=" * ((-len(value)) % 4)
        return len(base64.b64decode(padded, validate=True)) == 32
    except Exception:
        return False


def _valid_reality_short_id(value: Any) -> bool:
    if value in (None, ""):
        return True
    return (
        isinstance(value, str)
        and len(value) <= 16
        and len(value) % 2 == 0
        and re.fullmatch(r"[0-9a-fA-F]+", value) is not None
    )


def _normalize_node(node: Node) -> Node:
    raw = node.raw
    if node.type == "vless":
        flow = raw.get("flow")
        if isinstance(flow, str) and flow in VLESS_FLOW_ALIASES:
            raw["flow"] = VLESS_FLOW_ALIASES[flow]
        tls = raw.get("tls")
        if isinstance(tls, dict):
            is_reality = isinstance(tls.get("reality"), dict)
            utls = tls.get("utls")
            fp = utls.get("fingerprint") if isinstance(utls, dict) else None
            if not isinstance(fp, str) or (fp and fp not in VALID_UTLS_FINGERPRINTS):
                # 非字符串或 mihomo 的 unsafe/未知指纹：普通 TLS 去掉 uTLS，REALITY 回落 chrome
                if is_reality:
                    tls["utls"] = {"enabled": True, "fingerprint": DEFAULT_REALITY_FINGERPRINT}
                else:
                    tls.pop("utls", None)
            elif is_reality and not fp:
                # sing-box 的 REALITY 客户端强制要求 uTLS，缺省对齐 Clash 侧固定使用的 chrome
                tls["utls"] = {"enabled": True, "fingerprint": DEFAULT_REALITY_FINGERPRINT}
    return node


def is_valid_node(node: Node | None) -> bool:
    """节点能否被 mihomo 与 sing-box 加载；解析边界用它过滤非法参数。"""
    if not isinstance(node, Node):
        return False
    if not isinstance(node.server, str) or not node.server.strip():
        return False
    port = node.server_port
    if not isinstance(port, int) or isinstance(port, bool) or not (1 <= port <= 65535):
        return False
    raw = node.raw
    if not isinstance(raw, dict):
        return False
    t = node.type
    if t == "vmess":
        security = raw.get("security", "auto")
        return (
            isinstance(raw.get("uuid"), str)
            and bool(raw["uuid"].strip())
            and isinstance(security, str)
            and security in VMESS_SECURITY_METHODS
        )
    if t == "vless":
        flow = raw.get("flow")
        if not (isinstance(raw.get("uuid"), str) and bool(raw["uuid"].strip())):
            return False
        if flow is not None and not (isinstance(flow, str) and flow in VLESS_FLOW_ALIASES):
            return False
        tls = raw.get("tls")
        if isinstance(tls, dict) and isinstance(tls.get("reality"), dict):
            reality = tls["reality"]
            if not _valid_reality_public_key(reality.get("public_key")):
                return False
            if not _valid_reality_short_id(reality.get("short_id")):
                return False
        return True
    if t == "trojan":
        return isinstance(raw.get("password"), str) and bool(raw["password"])
    if t == "shadowsocks":
        method = raw.get("method")
        password = raw.get("password")
        if not isinstance(method, str) or method not in SS_METHODS:
            return False
        if not isinstance(password, str):
            return False
        if method in _SS_2022_KEY_BYTES:
            return _valid_2022_key(method, password)
        return True
    if t == "hysteria2":
        if not isinstance(raw.get("password"), str):
            return False
        tls = raw.get("tls")
        if not (isinstance(tls, dict) and bool(tls.get("enabled"))):
            return False
        obfs = raw.get("obfs")
        if obfs:
            if not isinstance(obfs, dict):
                return False
            if obfs.get("type") != "salamander":
                return False
            password = obfs.get("password")
            if not (isinstance(password, str) and bool(password)):
                return False
        return True
    if t == "hysteria":
        return isinstance(raw.get("auth_str", ""), str)
    if t == "tuic":
        return (
            isinstance(raw.get("uuid"), str)
            and bool(raw["uuid"].strip())
            and isinstance(raw.get("password"), str)
        )
    if t == "anytls":
        return isinstance(raw.get("password"), str) and bool(raw["password"])
    return t in ("socks", "http", "shadowsocksr")


def _finalize_node(node: Node | None) -> Node | None:
    if node is None:
        return None
    _normalize_node(node)
    return node if is_valid_node(node) else None


# ============================================================
# URL 解析器（各协议）
# ============================================================

def _name(parsed) -> str:
    if parsed.fragment:
        return unquote(parsed.fragment)
    return ""


def parse_vmess(url: str) -> Node | None:
    """vmess://base64({...})"""
    body = url[len("vmess://"):]
    decoded = b64decode(body)
    if not decoded.startswith("{"):
        return None
    try:
        v = json.loads(decoded)
    except Exception:
        return None

    server = v.get("add", "")
    port = _parse_port(v.get("port"))
    if not server or port is None:
        return None

    raw = {
        "uuid": v.get("id", ""),
        "security": (v.get("scy") or v.get("type", "auto") or "auto"),
        "alter_id": int(v.get("aid", 0) or 0),
    }
    if v.get("tls"):
        raw["tls"] = {
            "enabled": True,
            "server_name": v.get("sni") or v.get("host") or server,
            "insecure": _strict_bool(v.get("allowInsecure")) or _strict_bool(v.get("insecure")),
        }
    net = str(v.get("net", "tcp") or "tcp").lower()
    if net == "ws":
        raw["transport"] = {
            "type": "ws",
            "path": v.get("path", "/"),
            "headers": {"Host": v.get("host", "")} if v.get("host") else {},
        }
    elif net == "grpc":
        raw["transport"] = {"type": "grpc", "service_name": v.get("path", "")}
    elif net == "h2":
        hosts = _split_hosts(v.get("host", server), server)
        raw["transport"] = {"type": "h2", "host": hosts, "path": v.get("path", "/")}
    elif net == "httpupgrade":
        host_val = str(v.get("host") or "")
        transport: dict[str, Any] = {"type": "httpupgrade", "path": v.get("path", "/") or "/"}
        if host_val:
            transport["host"] = host_val
        raw["transport"] = transport

    return Node("vmess", v.get("ps") or f"vmess-{server}", server, port, raw)


def parse_vless(url: str) -> Node | None:
    """vless://uuid@host:port?params#name"""
    p = urlparse(url)
    if not p.hostname or not p.port:
        return None
    q = parse_qs(p.query)
    raw: dict[str, Any] = {"uuid": unquote(p.username or "")}

    sec = (q.get("security", [""])[0]).lower()
    sni = q.get("sni", [""])[0] or q.get("peer", [""])[0] or p.hostname
    flow = q.get("flow", [""])[0]
    if flow:
        raw["flow"] = flow

    if sec in ("tls", "reality", "xtls"):
        tls: dict[str, Any] = {"enabled": True, "server_name": sni, "insecure": _query_true(q, "allowInsecure", "insecure")}
        if sec == "reality":
            tls["reality"] = {
                "enabled": True,
                "public_key": q.get("pbk", [""])[0],
                "short_id": q.get("sid", [""])[0],
            }
        fp = q.get("fp", [""])[0]
        if fp:
            tls["utls"] = {"enabled": True, "fingerprint": fp}
        raw["tls"] = tls

    net = (q.get("type", ["tcp"])[0] or "tcp").lower()
    transport = _uri_transport(q, net, p.hostname)
    if transport:
        raw["transport"] = transport

    return Node("vless", _name(p) or f"vless-{p.hostname}", p.hostname, p.port, raw)


def parse_trojan(url: str) -> Node | None:
    """trojan://password@host:port?params#name"""
    p = urlparse(url)
    if not p.hostname or not p.port:
        return None
    q = parse_qs(p.query)
    sni = q.get("sni", [""])[0] or q.get("peer", [""])[0] or p.hostname
    raw: dict[str, Any] = {
        "password": unquote(p.username or ""),
        "tls": {"enabled": True, "server_name": sni, "insecure": _query_true(q, "allowInsecure", "insecure")},
    }
    net = (q.get("type", ["tcp"])[0] or "tcp").lower()
    transport = _uri_transport(q, net, p.hostname)
    if transport:
        raw["transport"] = transport
    return Node("trojan", _name(p) or f"trojan-{p.hostname}", p.hostname, p.port, raw)


def parse_ss(url: str) -> Node | None:
    """ss://base64(method:password)@host:port#name 或 ss://base64(method:password@host:port)#name"""
    body = url[len("ss://"):]
    name = ""
    if "#" in body:
        body, name = body.split("#", 1)
        name = unquote(name)
    plugin = ""
    if "?" in body:
        body, query = body.split("?", 1)
        q = parse_qs(query)
        if "plugin" in q:
            plugin = unquote(q["plugin"][0])

    if "@" in body:
        userinfo, hostport = body.rsplit("@", 1)
        plain = unquote(userinfo)
        if ":" in plain:
            # SIP002 明文 userinfo（AEAD-2022 要求）：method/password 各自百分号编码
            method, password = plain.split(":", 1)
        else:
            userinfo_dec = b64decode(userinfo)
            if ":" not in userinfo_dec:
                return None
            method, password = userinfo_dec.split(":", 1)
    else:
        decoded = b64decode(body)
        if "@" not in decoded or ":" not in decoded:
            return None
        userinfo, hostport = decoded.rsplit("@", 1)
        if ":" not in userinfo:
            return None
        method, password = userinfo.split(":", 1)

    # 处理 IPv6
    if hostport.startswith("["):
        m = re.match(r"\[([^\]]+)\]:(\d+)", hostport)
        if not m:
            return None
        host, port = m.group(1), int(m.group(2))
    else:
        if hostport.count(":") != 1:
            return None
        host, port = hostport.rsplit(":", 1)
        port = int(port)

    raw: dict[str, Any] = {"method": method, "password": password}
    if plugin:
        raw["plugin"] = plugin.split(";", 1)[0]
        if ";" in plugin:
            raw["plugin_opts"] = plugin.split(";", 1)[1]
    return Node("shadowsocks", name or f"ss-{host}", host, port, raw)


def parse_ssr(url: str) -> Node | None:
    """ssr://base64(host:port:protocol:method:obfs:base64(password)/?params)"""
    body = url[len("ssr://"):]
    decoded = b64decode(body)
    if "/?" not in decoded:
        return None
    head, query = decoded.split("/?", 1)
    parts = head.rsplit(":", 5)
    if len(parts) != 6:
        return None
    host, port, protocol, method, obfs, password_b64 = parts
    if host.startswith("[") and host.endswith("]"):
        host = host[1:-1]
    password = b64decode(password_b64)
    port_num = _parse_port(port)
    if port_num is None:
        return None
    q = parse_qs(query)
    name = b64decode(q.get("remarks", [""])[0]) if q.get("remarks") else ""
    raw = {
        "method": method,
        "password": password,
        "protocol": protocol,
        "obfs": obfs,
    }
    if q.get("obfsparam"):
        raw["obfs_param"] = b64decode(q["obfsparam"][0])
    if q.get("protoparam"):
        raw["protocol_param"] = b64decode(q["protoparam"][0])
    # sing-box 用 shadowsocksr type
    return Node("shadowsocksr", name or f"ssr-{host}", host, port_num, raw)


def parse_hysteria2(url: str) -> Node | None:
    """hysteria2://auth@host:port?params#name"""
    p = urlparse(url)
    if not p.hostname or not p.port:
        return None
    q = parse_qs(p.query)
    raw: dict[str, Any] = {
        "password": unquote(p.username or "") or q.get("auth", [""])[0],
        "tls": {
            "enabled": True,
            "server_name": q.get("sni", [p.hostname])[0],
            "insecure": _query_true(q, "insecure", "allowInsecure"),
        },
    }
    if q.get("obfs", [""])[0]:
        raw["obfs"] = {"type": q["obfs"][0], "password": q.get("obfs-password", [""])[0]}
    return Node("hysteria2", _name(p) or f"hy2-{p.hostname}", p.hostname, p.port, raw)


def parse_hysteria(url: str) -> Node | None:
    """hysteria://host:port?params#name"""
    p = urlparse(url)
    if not p.hostname or not p.port:
        return None
    q = parse_qs(p.query)
    raw: dict[str, Any] = {
        "auth_str": q.get("auth", [""])[0] or unquote(p.username or ""),
        "up_mbps": int(q.get("upmbps", ["10"])[0]),
        "down_mbps": int(q.get("downmbps", ["50"])[0]),
        "tls": {
            "enabled": True,
            "server_name": q.get("peer", [p.hostname])[0],
            "insecure": _query_true(q, "insecure", "allowInsecure"),
        },
    }
    if q.get("obfs", [""])[0]:
        raw["obfs"] = q["obfs"][0]
    return Node("hysteria", _name(p) or f"hy-{p.hostname}", p.hostname, p.port, raw)


def parse_tuic(url: str) -> Node | None:
    """tuic://uuid:password@host:port?params#name"""
    p = urlparse(url)
    if not p.hostname or not p.port:
        return None
    userinfo = unquote(p.username or "")
    password = unquote(p.password or "")
    if not password and ":" in userinfo:
        userinfo, password = userinfo.split(":", 1)
    q = parse_qs(p.query)
    raw: dict[str, Any] = {
        "uuid": userinfo,
        "password": password,
        "congestion_control": q.get("congestion_control", ["bbr"])[0],
        "tls": {
            "enabled": True,
            "server_name": q.get("sni", [p.hostname])[0],
            "alpn": q.get("alpn", ["h3"])[0].split(","),
            "insecure": _query_true(q, "insecure", "allowInsecure"),
        },
    }
    return Node("tuic", _name(p) or f"tuic-{p.hostname}", p.hostname, p.port, raw)


def parse_anytls(url: str) -> Node | None:
    """anytls://password@host:port?sni=...#name"""
    p = urlparse(url)
    if not p.hostname or not p.port:
        return None
    q = parse_qs(p.query)
    raw: dict[str, Any] = {
        "password": unquote(p.username or ""),
        "tls": {
            "enabled": True,
            "server_name": q.get("sni", [p.hostname])[0],
            "insecure": _query_true(q, "insecure", "allowInsecure"),
        },
    }
    return Node("anytls", _name(p) or f"anytls-{p.hostname}", p.hostname, p.port, raw)


def parse_socks(url: str) -> Node | None:
    """socks5://[user:pass@]host:port#name 或 socks://"""
    p = urlparse(url)
    if not p.hostname or not p.port:
        return None
    raw: dict[str, Any] = {"version": "5"}
    if p.username:
        raw["username"] = unquote(p.username)
        raw["password"] = unquote(p.password or "")
    return Node("socks", _name(p) or f"socks-{p.hostname}", p.hostname, p.port, raw)


def parse_http(url: str) -> Node | None:
    """http://user:pass@host:port#name 或 https://"""
    p = urlparse(url)
    if not p.hostname or not p.port:
        return None
    raw: dict[str, Any] = {}
    if p.username:
        raw["username"] = unquote(p.username)
        raw["password"] = unquote(p.password or "")
    if p.scheme == "https":
        raw["tls"] = {
            "enabled": True,
            "server_name": p.hostname,
            "insecure": _query_true(parse_qs(p.query), "allowInsecure", "insecure"),
        }
    return Node("http", _name(p) or f"http-{p.hostname}", p.hostname, p.port, raw)


# ============================================================
# Clash YAML 节点 → Node
# ============================================================

def _parse_clash_proxy(p: dict[str, Any]) -> Node | None:
    """从 Clash YAML proxy dict 创建 Node（未做边界校验）"""
    ptype = p.get("type", "").lower()
    server = p.get("server", "")
    port = _parse_port(p.get("port"))
    name = p.get("name", "") or f"{ptype}-{server}"
    if not server or port is None:
        return None
    net = str(p.get("network", "tcp") or "tcp").lower()

    if ptype == "vmess":
        raw = {
            "uuid": p.get("uuid", ""),
            "security": p.get("cipher", "auto"),
            "alter_id": int(p.get("alterId", 0) or 0),
        }
        if p.get("tls"):
            raw["tls"] = {
                "enabled": True,
                "server_name": p.get("servername", server),
                "insecure": _strict_bool(p.get("skip-cert-verify", False)),
            }
        transport = _clash_transport_from(p, net)
        if transport:
            raw["transport"] = transport
        return Node("vmess", name, server, port, raw)

    if ptype == "vless":
        raw = {"uuid": p.get("uuid", "")}
        if p.get("flow"):
            raw["flow"] = p["flow"]
        if p.get("tls") or p.get("reality-opts"):
            tls = {
                "enabled": True,
                "server_name": p.get("servername", server),
                "insecure": _strict_bool(p.get("skip-cert-verify", False)),
            }
            r = p.get("reality-opts", {}) or {}
            if r:
                tls["reality"] = {
                    "enabled": True,
                    "public_key": r.get("public-key", ""),
                    "short_id": r.get("short-id", ""),
                }
            fp = p.get("client-fingerprint")
            if isinstance(fp, str) and fp:
                tls["utls"] = {"enabled": True, "fingerprint": fp}
            raw["tls"] = tls
        transport = _clash_transport_from(p, net)
        if transport:
            raw["transport"] = transport
        return Node("vless", name, server, port, raw)

    if ptype == "trojan":
        raw = {
            "password": p.get("password", ""),
            "tls": {
                "enabled": True,
                "server_name": p.get("sni", server),
                "insecure": _strict_bool(p.get("skip-cert-verify", False)),
            },
        }
        transport = _clash_transport_from(p, net)
        if transport:
            raw["transport"] = transport
        return Node("trojan", name, server, port, raw)

    if ptype in ("ss", "shadowsocks"):
        raw = {"method": p.get("cipher", "aes-128-gcm"), "password": p.get("password", "")}
        return Node("shadowsocks", name, server, port, raw)

    if ptype in ("ssr", "shadowsocksr"):
        raw = {
            "method": p.get("cipher", ""),
            "password": p.get("password", ""),
            "protocol": p.get("protocol", "origin"),
            "obfs": p.get("obfs", "plain"),
        }
        if p.get("protocol-param"):
            raw["protocol_param"] = p["protocol-param"]
        if p.get("obfs-param"):
            raw["obfs_param"] = p["obfs-param"]
        return Node("shadowsocksr", name, server, port, raw)

    if ptype == "hysteria2":
        raw = {
            "password": p.get("password", "") or p.get("auth", ""),
            "tls": {
                "enabled": True,
                "server_name": p.get("sni", server),
                "insecure": _strict_bool(p.get("skip-cert-verify", False)),
            },
        }
        if p.get("obfs"):
            raw["obfs"] = {"type": p["obfs"], "password": p.get("obfs-password", "")}
        return Node("hysteria2", name, server, port, raw)

    if ptype == "hysteria":
        raw = {
            "auth_str": p.get("auth-str", "") or p.get("auth_str", ""),
            "up_mbps": int(p.get("up", "10").split()[0] if isinstance(p.get("up"), str) else p.get("up", 10)),
            "down_mbps": int(p.get("down", "50").split()[0] if isinstance(p.get("down"), str) else p.get("down", 50)),
            "tls": {
                "enabled": True,
                "server_name": p.get("sni", server),
                "insecure": _strict_bool(p.get("skip-cert-verify", False)),
            },
        }
        return Node("hysteria", name, server, port, raw)

    if ptype == "tuic":
        raw = {
            "uuid": p.get("uuid", ""),
            "password": p.get("password", ""),
            "congestion_control": p.get("congestion-controller", "bbr"),
            "tls": {
                "enabled": True,
                "server_name": p.get("sni", server),
                "alpn": p.get("alpn", ["h3"]),
                "insecure": _strict_bool(p.get("skip-cert-verify", False)),
            },
        }
        return Node("tuic", name, server, port, raw)

    if ptype == "anytls":
        raw = {
            "password": p.get("password", ""),
            "tls": {
                "enabled": True,
                "server_name": p.get("sni", server),
                "insecure": _strict_bool(p.get("skip-cert-verify", False)),
            },
        }
        return Node("anytls", name, server, port, raw)

    if ptype in ("socks", "socks5"):
        raw = {"version": "5"}
        if p.get("username"):
            raw["username"] = p["username"]
            raw["password"] = p.get("password", "")
        return Node("socks", name, server, port, raw)

    if ptype in ("http", "https"):
        raw: dict[str, Any] = {}
        if p.get("username"):
            raw["username"] = p["username"]
            raw["password"] = p.get("password", "")
        if ptype == "https" or p.get("tls"):
            raw["tls"] = {
                "enabled": True,
                "server_name": server,
                "insecure": _strict_bool(p.get("skip-cert-verify", False)),
            }
        return Node("http", name, server, port, raw)

    return None


def parse_clash_proxy(p: dict[str, Any]) -> Node | None:
    """解析 Clash proxy 并在边界处过滤客户端无法加载的非法节点。"""
    return _finalize_node(_parse_clash_proxy(p))


# ============================================================
# 统一入口
# ============================================================

URL_PARSERS = {
    "vmess": parse_vmess,
    "vless": parse_vless,
    "trojan": parse_trojan,
    "ss": parse_ss,
    "ssr": parse_ssr,
    "hysteria": parse_hysteria,
    "hy": parse_hysteria,
    "hysteria2": parse_hysteria2,
    "hy2": parse_hysteria2,
    "tuic": parse_tuic,
    "anytls": parse_anytls,
    "socks5": parse_socks,
    "socks": parse_socks,
    "http": parse_http,
    "https": parse_http,
}


def parse_url(url: str, errors: list[str] | None = None) -> Node | None:
    """解析单个节点 URL"""
    url = url.strip()
    if "://" not in url:
        return None
    scheme = url.split("://", 1)[0].lower()
    parser = URL_PARSERS.get(scheme)
    if not parser:
        return None
    try:
        node = parser(url)
        valid = _finalize_node(node)
        if node is not None and valid is None and errors is not None:
            errors.append(f"{scheme}: invalid node parameters")
        return valid
    except Exception as exc:
        if errors is not None:
            errors.append(f"{scheme}: {type(exc).__name__}: {exc}")
        return None


# 解析时遇到 base64 / 普通文本, 单条源最大的可解析字节数
# 防止恶意源喂几 GB payload 吃光内存 (mheidari-all 单源 4MB 已经接近临界)
MAX_PARSE_BYTES = 10 * 1024 * 1024


CLASH_INSECURE_EXPLICIT_KEY = "x-insecure-explicit"


def _nodes_from_clash_doc(data: dict[str, Any]) -> list[Node]:
    nodes: list[Node] = []
    proxies = data.get("proxies")
    if not isinstance(proxies, list):
        return nodes
    for p in proxies:
        if not isinstance(p, dict):
            continue
        try:
            n = parse_clash_proxy(p)
        except Exception as exc:
            logger.debug("skipped malformed Clash proxy: %s", exc)
            n = None
        if n:
            nodes.append(n)
    return nodes


def parse_clash_document(text: str) -> tuple[list[Node], bool]:
    """解析 Clash YAML 文档，并报告顶层是否声明了显式证书策略。

    旧版生成器对所有 TLS 节点无条件写 skip-cert-verify，无法与真实豁免区分；
    新版产物用 x-insecure-explicit: true 声明节点上的 skip-cert-verify 是真实策略。
    """
    try:
        data = yaml.safe_load(text)
    except Exception:
        return [], False
    if not isinstance(data, dict):
        return [], False
    return _nodes_from_clash_doc(data), data.get(CLASH_INSECURE_EXPLICIT_KEY) is True


def parse_content(text: str) -> list[Node]:
    """从订阅内容中提取所有节点（自动识别格式）"""
    text = text.strip()
    if not text:
        return []

    # §2.3 防止恶意大文件把整篇 base64 一次性 decode 到内存
    if len(text) > MAX_PARSE_BYTES:
        logger.warning("parse_content: input too large (%d bytes), truncate to %d", len(text), MAX_PARSE_BYTES)
        text = text[:MAX_PARSE_BYTES]

    nodes: list[Node] = []

    # 1) YAML (Clash)
    if "proxies:" in text[:2000] or text.startswith("proxies:"):
        try:
            data = yaml.safe_load(text)
        except Exception:
            data = None
        if isinstance(data, dict):
            nodes = _nodes_from_clash_doc(data)
            if nodes:
                return nodes

    # 2) Base64 编码的订阅。忽略注释行后再判断，避免注释前缀导致整段漏解析。
    content_lines = [line.strip() for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#")]
    candidate = "".join(content_lines)
    if "://" not in text[:200] and is_b64(candidate):
        decoded = b64decode(candidate)
        if "://" in decoded or "proxies:" in decoded:
            text = decoded

    # 3) 纯文本：逐行匹配 URL
    url_re = re.compile(r"(?<![A-Za-z0-9+.-])(vmess|vless|trojan|ssr|ss|hysteria2|hy2|hysteria|hy|tuic|anytls|socks5|socks|https?)://[^\s<>'\"]+")
    parse_errors: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        for match in url_re.finditer(line):
            url = match.group(0).strip("'\",;")
            n = parse_url(url, parse_errors)
            if n:
                nodes.append(n)

    if parse_errors:
        logger.warning("skipped %d invalid node URLs while parsing subscription content", len(parse_errors))
    return nodes
