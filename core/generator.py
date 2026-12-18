"""
订阅文件生成器
输出多种格式:
- {prefix}.json   : sing-box 完整配置（Karing 直接导入）
- {prefix}.yaml   : Clash Meta YAML
- {prefix}.txt    : V2Ray base64 订阅
- {prefix}.urls   : 节点 URL 列表（一行一个）
"""
from __future__ import annotations

import base64
import json
import os
import re
from dataclasses import replace
from typing import Any
from urllib.parse import quote

import yaml

from core.parser import (
    CLASH_INSECURE_EXPLICIT_KEY,
    Node,
    header_host,
    parse_clash_document,
    parse_content,
)
from core.path_safety import confine_path, confine_prefix


class _ClashDumper(yaml.SafeDumper):
    """PyYAML 用 YAML 1.1 规则决定是否加引号，会把 08/09 这类字符串写成裸值，
    go-yaml（mihomo）按数字解析后报 invalid REALITY short ID。这里对这些值强制加引号。"""


_AMBIGUOUS_PLAIN_RE = re.compile(r"^[-+]?(?:0[0-9]+|0x[0-9a-fA-F]+|0o[0-7]+|[0-9]+(?:\.[0-9]+)?(?:[eE][-+]?[0-9]+)?)$")


def _represent_str(dumper: yaml.SafeDumper, data: str) -> yaml.ScalarNode:
    style = "'" if _AMBIGUOUS_PLAIN_RE.match(data) or data.lower() in ("true", "false", "null", "~") else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)


_ClashDumper.add_representer(str, _represent_str)


def atomic_write(path: str, content: str, encoding: str = "utf-8") -> None:
    """原子写文件：先写 .tmp 再 rename，避免中途崩溃留半截文件。

    §R4 修复：CI 30min timeout 被杀时，直接 open("w") 会留损坏的订阅文件。
    rename 在 POSIX 上是原子操作，要么旧文件完整，要么新文件完整。
    """
    import os
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding=encoding) as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)


# ============================================================
# 国旗 emoji → 地区分组
# ============================================================

# 常见地区 → 分组名映射
_REGION_NAMES = {
    "HK": "🇭🇰 香港", "TW": "🇹🇼 台湾", "JP": "🇯🇵 日本", "KR": "🇰🇷 韩国",
    "SG": "🇸🇬 新加坡", "US": "🇺🇸 美国", "GB": "🇬🇧 英国", "DE": "🇩🇪 德国",
    "FR": "🇫🇷 法国", "CA": "🇨🇦 加拿大", "AU": "🇦🇺 澳大利亚", "IN": "🇮🇳 印度",
    "MY": "🇲🇾 马来西亚", "TH": "🇹🇭 泰国", "PH": "🇵🇭 菲律宾", "ID": "🇮🇩 印尼",
    "VN": "🇻🇳 越南", "RU": "🇷🇺 俄罗斯", "NL": "🇳🇱 荷兰", "TR": "🇹🇷 土耳其",
    "BR": "🇧🇷 巴西", "AR": "🇦🇷 阿根廷", "CL": "🇨🇱 智利", "MX": "🇲🇽 墨西哥",
}


def _std_b64_no_pad(value: str) -> str:
    return base64.b64encode(value.encode()).decode().rstrip("=")


def _flag_to_cc(flag_emoji: str) -> str:
    """国旗 emoji → ISO 国家代码 (e.g. '🇺🇸' → 'US')"""
    if len(flag_emoji) < 2:
        return ""
    cp0 = ord(flag_emoji[0])
    cp1 = ord(flag_emoji[1])
    # Regional Indicator Symbol range: 0x1F1E6..0x1F1FF
    if 0x1F1E6 <= cp0 <= 0x1F1FF and 0x1F1E6 <= cp1 <= 0x1F1FF:
        return chr(cp0 - 0x1F1E6 + ord("A")) + chr(cp1 - 0x1F1E6 + ord("A"))
    return ""


def _extract_region(tag: str, server: str | None = None, flag_map: dict[str, str] | None = None) -> str:
    """从节点 tag 前缀国旗或 GeoIP 映射提取地区分组名。"""
    if tag:
        flag = tag[:2] if len(tag) >= 2 else ""
        cc = _flag_to_cc(flag)
        if cc:
            return _REGION_NAMES.get(cc, f"{flag} 其他")
    if server and flag_map:
        flag = flag_map.get(server, "")
        cc = _flag_to_cc(flag)
        if cc:
            return _REGION_NAMES.get(cc, f"{flag} 其他")
    return "其他"


# ============================================================
# Tag 长度限制
# ============================================================

MAX_TAG_LENGTH = 48


def _clamp_tag(tag: str) -> str:
    """限制 tag 长度，超出则截断（保留末尾字符用于区分）

    §2.1 截断符从 `…` 改成 `(…)` 兼容老客户端显示
    """
    if len(tag) <= MAX_TAG_LENGTH:
        return tag
    return tag[:MAX_TAG_LENGTH - 3] + "(…)"


def _unique_clamped_tag(tag: str, used: set[str], next_seq: dict[str, int]) -> str:
    base = _clamp_tag(tag)
    candidate = base
    if candidate in used:
        seq = 1
        while True:
            suffix = f"#{seq}"
            prefix = base[:MAX_TAG_LENGTH - len(suffix)]
            # 不同 base 截短后可能生成同一候选名：按候选前缀共享分配进度，避免各自从 1 重扫
            ns_key = f"{len(prefix)}:{prefix}"
            shared = next_seq.get(ns_key, 1)
            if shared > seq:
                seq = shared
                continue
            candidate = f"{prefix}{suffix}"
            seq += 1
            next_seq[ns_key] = seq
            if candidate not in used:
                break
    used.add(candidate)
    return candidate


# sing-box 内建 outbound tag 为小写 direct/proxy；Mihomo 另注册这组大写内建 proxy 名，
# 同名节点会让 mihomo -t 报 duplicate name 并拒绝整份 YAML。
# GLOBAL 虽不报错，但 Mihomo 加载时用内建 selector 覆盖同名节点，实际节点不可达。
_BASE_RESERVED_TAGS: frozenset[str] = frozenset({
    "direct", "proxy",
    "DIRECT", "REJECT", "REJECT-DROP", "COMPATIBLE", "PASS", "PASS-RULE", "GLOBAL",
    "♻️ Auto", "🚀 Proxy", "其他", *_REGION_NAMES.values(),
})


def _reserved_tags(nodes: list[Node], flag_map: dict[str, str] | None = None) -> set[str]:
    """客户端内建 outbound / 分组名不能被节点 tag 占用，否则客户端拒绝整份配置。"""
    reserved = set(_BASE_RESERVED_TAGS)
    for n in nodes:
        reserved.add(_extract_region(n.tag, n.server, flag_map))
    return reserved


def _prepare_nodes(nodes: list[Node], flag_map: dict[str, str] | None = None) -> list[Node]:
    """返回 tag 已截断且唯一的新节点列表，不修改输入对象。"""
    used = _reserved_tags(nodes, flag_map)
    next_seq: dict[str, int] = {}
    return [replace(n, tag=_unique_clamped_tag(n.tag, used, next_seq)) for n in nodes]


def _ensure_unique_tags(nodes: list[Node]) -> None:
    """确保所有节点的 tag 唯一，如有重复则添加数字后缀。"""
    prepared = _prepare_nodes(nodes)
    for target, source in zip(nodes, prepared):
        target.tag = source.tag


# ============================================================
# Node → URL (V2Ray 订阅格式)
# ============================================================

def _url_host(server: str) -> str:
    """URL 主机位置：IPv6 必须加方括号，否则会被当作 port 分隔符截断。"""
    host = str(server or "").strip()
    if host.startswith("[") and host.endswith("]"):
        return host
    if ":" in host:
        return f"[{host}]"
    return host


def _enc(value: Any) -> str:
    """URI 组件编码：保留字符和 `/` 全部转义，避免密码/路径截断 URL。"""
    return quote(str(value if value is not None else ""), safe="")


def _encode_query(params: list[tuple[str, str]]) -> str:
    return "&".join(f"{key}={_enc(value)}" for key, value in params)


def _transport_host(tp: dict[str, Any]) -> str:
    host = tp.get("host")
    if isinstance(host, list):
        return ",".join(str(h) for h in host if h not in (None, ""))
    if host:
        return str(host)
    return header_host(tp.get("headers"))


def _transport_uri_params(tp: dict[str, Any]) -> list[tuple[str, str]]:
    tp_type = tp.get("type")
    if not tp_type:
        return []
    uri_type = "http" if tp_type == "h2" else str(tp_type)
    params: list[tuple[str, str]] = [("type", uri_type)]
    if tp_type == "ws":
        params.append(("path", str(tp.get("path", "/"))))
        host_header = header_host(tp.get("headers"))
        if host_header:
            params.append(("host", host_header))
    elif tp_type == "grpc":
        params.append(("serviceName", str(tp.get("service_name", ""))))
    elif tp_type == "h2":
        params.append(("path", str(tp.get("path", "/"))))
        hosts = tp.get("host", [])
        host = ",".join(str(h) for h in hosts) if isinstance(hosts, list) else str(hosts or "")
        if host:
            params.append(("host", host))
    elif tp_type == "httpupgrade":
        params.append(("path", str(tp.get("path", "/"))))
        host_val = _transport_host(tp)
        if host_val:
            params.append(("host", host_val))
    return params


def node_to_url(n: Node) -> str:
    t = n.type
    r = n.raw
    host = _url_host(n.server)

    if t == "vmess":
        tp = r.get("transport", {}) or {}
        if tp.get("type") == "http":
            return ""
        cfg = {
            "v": "2",
            "ps": n.tag,
            "add": n.server,
            "port": str(n.server_port),
            "id": r.get("uuid", ""),
            "aid": str(r.get("alter_id", 0)),
            "scy": r.get("security", "auto"),
            "net": "tcp",
            "type": "none",
            "host": "",
            "path": "",
            "tls": "",
            "sni": "",
        }
        if r.get("tls", {}).get("enabled"):
            cfg["tls"] = "tls"
            cfg["sni"] = r["tls"].get("server_name", "")
            if r["tls"].get("insecure"):
                cfg["allowInsecure"] = True
        if tp.get("type") == "ws":
            cfg["net"] = "ws"
            cfg["path"] = tp.get("path", "/")
            cfg["host"] = header_host(tp.get("headers"))
        elif tp.get("type") == "grpc":
            cfg["net"] = "grpc"
            cfg["path"] = tp.get("service_name", "")
        elif tp.get("type") == "h2":
            cfg["net"] = "h2"
            cfg["path"] = tp.get("path", "/")
            hosts = tp.get("host", [])
            cfg["host"] = ",".join(str(h) for h in hosts) if isinstance(hosts, list) else str(hosts or "")
        elif tp.get("type") == "httpupgrade":
            cfg["net"] = "httpupgrade"
            cfg["path"] = tp.get("path", "/")
            cfg["host"] = _transport_host(tp)
        body = base64.b64encode(json.dumps(cfg, ensure_ascii=False, separators=(",", ":")).encode()).decode()
        return f"vmess://{body}"

    if t == "vless":
        tp = r.get("transport", {}) or {}
        if tp.get("type") == "http":
            return ""
        params: list[tuple[str, str]] = []
        tls = r.get("tls", {}) or {}
        if tls.get("enabled"):
            reality = tls.get("reality") or {}
            if reality.get("public_key") or reality.get("enabled"):
                params.append(("security", "reality"))
                params.append(("pbk", str(reality.get("public_key", ""))))
                if reality.get("short_id"):
                    params.append(("sid", str(reality["short_id"])))
            else:
                params.append(("security", "tls"))
            fp = (tls.get("utls") or {}).get("fingerprint")
            if fp:
                params.append(("fp", str(fp)))
            params.append(("sni", str(tls.get("server_name", ""))))
            if tls.get("insecure"):
                params.append(("allowInsecure", "1"))
        if r.get("flow"):
            params.append(("flow", str(r["flow"])))
        if tp.get("type"):
            params.extend(_transport_uri_params(tp))
        else:
            params.append(("type", "tcp"))
        return f"vless://{_enc(r.get('uuid', ''))}@{host}:{n.server_port}?{_encode_query(params)}#{_enc(n.tag)}"

    if t == "trojan":
        tp = r.get("transport", {}) or {}
        if tp.get("type") == "http":
            return ""
        tls = r.get("tls", {}) or {}
        params = [("sni", str(tls.get("server_name", n.server)))]
        if tp.get("type"):
            params.extend(_transport_uri_params(tp))
        if tls.get("insecure"):
            params.append(("allowInsecure", "1"))
        return f"trojan://{_enc(r.get('password', ''))}@{host}:{n.server_port}?{_encode_query(params)}#{_enc(n.tag)}"

    if t == "shadowsocks":
        method = str(r.get("method", ""))
        password = str(r.get("password", ""))
        if method.startswith("2022-blake3-"):
            # SIP002：AEAD-2022 不得用 Base64URL，method/password 各自百分号编码
            url = f"ss://{_enc(method)}:{_enc(password)}@{host}:{n.server_port}"
        else:
            userinfo = f"{method}:{password}"
            b64 = base64.urlsafe_b64encode(userinfo.encode()).decode().rstrip("=")
            url = f"ss://{b64}@{host}:{n.server_port}"
        if r.get("plugin"):
            opts = r["plugin"]
            if r.get("plugin_opts"):
                opts = f"{opts};{r['plugin_opts']}"
            url += f"?plugin={_enc(opts)}"
        return f"{url}#{_enc(n.tag)}"

    if t == "shadowsocksr":
        password_b64 = _std_b64_no_pad(r.get("password", ""))
        head = f"{host}:{n.server_port}:{r.get('protocol', 'origin')}:{r.get('method', '')}:{r.get('obfs', 'plain')}:{password_b64}"
        ssr_params = [f"remarks={_enc(_std_b64_no_pad(n.tag))}"]
        if r.get("obfs_param"):
            ssr_params.append(f"obfsparam={_enc(_std_b64_no_pad(r['obfs_param']))}")
        if r.get("protocol_param"):
            ssr_params.append(f"protoparam={_enc(_std_b64_no_pad(r['protocol_param']))}")
        full = f"{head}/?{'&'.join(ssr_params)}"
        return "ssr://" + _std_b64_no_pad(full)

    if t == "hysteria2":
        tls = r.get("tls", {}) or {}
        params = [("sni", str(tls.get("server_name", n.server)))]
        if tls.get("insecure"):
            params.append(("insecure", "1"))
        if r.get("obfs"):
            params.append(("obfs", str(r["obfs"].get("type", ""))))
            params.append(("obfs-password", str(r["obfs"].get("password", ""))))
        return f"hysteria2://{_enc(r.get('password', ''))}@{host}:{n.server_port}?{_encode_query(params)}#{_enc(n.tag)}"

    if t == "hysteria":
        tls = r.get("tls", {}) or {}
        params = [
            ("auth", str(r.get("auth_str", ""))),
            ("peer", str(tls.get("server_name", n.server))),
            ("upmbps", str(r.get("up_mbps", 10))),
            ("downmbps", str(r.get("down_mbps", 50))),
        ]
        if tls.get("insecure"):
            params.append(("insecure", "1"))
        return f"hysteria://{host}:{n.server_port}?{_encode_query(params)}#{_enc(n.tag)}"

    if t == "tuic":
        tls = r.get("tls", {}) or {}
        params = [
            ("sni", str(tls.get("server_name", n.server))),
            ("alpn", ",".join(tls.get("alpn", ["h3"]))),
            ("congestion_control", str(r.get("congestion_control", "bbr"))),
        ]
        if tls.get("insecure"):
            params.append(("insecure", "1"))
        return f"tuic://{_enc(r.get('uuid', ''))}:{_enc(r.get('password', ''))}@{host}:{n.server_port}?{_encode_query(params)}#{_enc(n.tag)}"

    if t == "anytls":
        tls = r.get("tls", {}) or {}
        params = [("sni", str(tls.get("server_name", n.server)))]
        if tls.get("insecure"):
            params.append(("insecure", "1"))
        return f"anytls://{_enc(r.get('password', ''))}@{host}:{n.server_port}?{_encode_query(params)}#{_enc(n.tag)}"

    if t == "socks":
        userinfo = ""
        if r.get("username"):
            userinfo = f"{_enc(r['username'])}:{_enc(r.get('password', ''))}@"
        return f"socks5://{userinfo}{host}:{n.server_port}#{_enc(n.tag)}"

    if t == "http":
        userinfo = ""
        if r.get("username"):
            userinfo = f"{_enc(r['username'])}:{_enc(r.get('password', ''))}@"
        tls = r.get("tls", {}) or {}
        scheme = "https" if tls.get("enabled") else "http"
        qs = "?allowInsecure=1" if tls.get("enabled") and tls.get("insecure") else ""
        return f"{scheme}://{userinfo}{host}:{n.server_port}{qs}#{_enc(n.tag)}"

    return ""


# ============================================================
# Node → Clash YAML proxy
# ============================================================

# Xray 26.9.8+ 的 REALITY 服务端要求 ClientHello 带 X25519MLKEM768。
# mihomo 当前锁定的 utls v1.8.7 里只有 chrome（HelloChrome_133）带这个 key share，
# firefox / safari / ios / qq 等都不带，random 约一半概率抽不到 chrome（MetaCubeX/mihomo#3193）。
# 所以 Clash 输出里 REALITY 节点统一用 chrome；mihomo 升级 utls 后可放开。
_REALITY_CLASH_FINGERPRINT = "chrome"


def _clash_reality_mlkem_enabled() -> bool:
    """环境变量 CLASH_REALITY_MLKEM 设为 0/false/no/off 时关闭 REALITY 的 ML-KEM 处理。

    关闭后 Clash 输出的 REALITY 节点不再带 support-x25519mlkem768，也不再强制 chrome
    指纹，恢复旧行为，供主要连接旧版 REALITY 服务端的 fork 使用。默认开启。
    """
    return os.environ.get("CLASH_REALITY_MLKEM", "1").strip().lower() not in ("0", "false", "no", "off")


def _apply_clash_transport(proxy: dict[str, Any], tp: dict[str, Any]) -> None:
    tp_type = tp.get("type")
    if tp_type == "ws":
        proxy["network"] = "ws"
        proxy["ws-opts"] = {"path": tp.get("path", "/"), "headers": tp.get("headers", {})}
    elif tp_type == "grpc":
        proxy["network"] = "grpc"
        proxy["grpc-opts"] = {"grpc-service-name": tp.get("service_name", "")}
    elif tp_type == "h2":
        proxy["network"] = "h2"
        proxy["h2-opts"] = {"path": tp.get("path", "/"), "host": tp.get("host", [])}
    elif tp_type == "http":
        # Clash network: http 对应 http-opts，不能写成 h2
        http_opts: dict[str, Any] = {"method": tp.get("method", "GET"), "path": [tp.get("path", "/")]}
        hosts = tp.get("host")
        if hosts:
            http_opts["host"] = list(hosts) if isinstance(hosts, list) else [str(hosts)]
        if tp.get("headers"):
            http_opts["headers"] = dict(tp["headers"])
        proxy["network"] = "http"
        proxy["http-opts"] = http_opts
    elif tp_type == "httpupgrade":
        host = _transport_host(tp)
        headers = dict(tp.get("headers") or {}) if isinstance(tp.get("headers"), dict) else {}
        for key in ("host", "HOST"):
            headers.pop(key, None)
        if host:
            headers["Host"] = host
        proxy["network"] = "ws"
        ws_opts: dict[str, Any] = {"path": tp.get("path", "/"), "headers": headers, "v2ray-http-upgrade": True}
        proxy["ws-opts"] = ws_opts


def node_to_clash(n: Node) -> dict[str, Any] | None:
    """把内部 Node 转成 Clash/mihomo 的 proxy 字典；不支持的协议返回 None。

    VLESS REALITY 节点默认固定使用 chrome 指纹并开启 support-x25519mlkem768，
    原因见 _REALITY_CLASH_FINGERPRINT 的注释；可用环境变量 CLASH_REALITY_MLKEM=0 关闭。
    """
    t, r = n.type, n.raw
    base: dict[str, Any] = {"name": n.tag, "server": n.server, "port": n.server_port}

    if t == "vmess":
        proxy = {**base, "type": "vmess", "uuid": r.get("uuid", ""),
                 "alterId": r.get("alter_id", 0), "cipher": r.get("security", "auto"),
                 "udp": True}
        if r.get("tls", {}).get("enabled"):
            r_tls = r["tls"]
            proxy["tls"] = True
            proxy["servername"] = r_tls.get("server_name", "")
            if r_tls.get("insecure"):
                proxy["skip-cert-verify"] = True
        _apply_clash_transport(proxy, r.get("transport", {}) or {})
        return proxy

    if t == "vless":
        proxy = {**base, "type": "vless", "uuid": r.get("uuid", ""), "udp": True}
        if r.get("flow"):
            proxy["flow"] = r["flow"]
        tls = r.get("tls", {})
        if tls.get("enabled"):
            proxy["tls"] = True
            proxy["servername"] = tls.get("server_name", "")
            if tls.get("insecure"):
                proxy["skip-cert-verify"] = True
            mlkem = bool(tls.get("reality")) and _clash_reality_mlkem_enabled()
            if tls.get("reality"):
                proxy["reality-opts"] = {
                    "public-key": tls["reality"].get("public_key", ""),
                    "short-id": tls["reality"].get("short_id", ""),
                }
                if mlkem:
                    # Xray 26.9.8+ 的 REALITY 服务端要求 X25519MLKEM768 密钥交换；
                    # mihomo/FlClash 默认不发，会认证失败（FlClash #2877）。
                    proxy["reality-opts"]["support-x25519mlkem768"] = True
            fp = (tls.get("utls") or {}).get("fingerprint")
            if mlkem:
                fp = _REALITY_CLASH_FINGERPRINT
            if fp:
                proxy["client-fingerprint"] = fp
        _apply_clash_transport(proxy, r.get("transport", {}) or {})
        return proxy

    if t == "trojan":
        r_tls = r.get("tls", {}) or {}
        proxy = {**base, "type": "trojan", "password": r.get("password", ""),
                 "sni": r_tls.get("server_name", n.server), "udp": True}
        if r_tls.get("insecure"):
            proxy["skip-cert-verify"] = True
        _apply_clash_transport(proxy, r.get("transport", {}) or {})
        return proxy

    if t == "shadowsocks":
        return {**base, "type": "ss", "cipher": r.get("method", ""),
                "password": r.get("password", ""), "udp": True}

    if t == "shadowsocksr":
        return {**base, "type": "ssr", "cipher": r.get("method", ""),
                "password": r.get("password", ""),
                "protocol": r.get("protocol", "origin"), "obfs": r.get("obfs", "plain"),
                "obfs-param": r.get("obfs_param", ""), "protocol-param": r.get("protocol_param", "")}

    if t == "hysteria2":
        r_tls = r.get("tls", {}) or {}
        proxy = {**base, "type": "hysteria2", "password": r.get("password", ""),
                 "sni": r_tls.get("server_name", n.server)}
        if r_tls.get("insecure"):
            proxy["skip-cert-verify"] = True
        if r.get("obfs"):
            proxy["obfs"] = r["obfs"].get("type", "")
            proxy["obfs-password"] = r["obfs"].get("password", "")
        return proxy

    if t == "hysteria":
        r_tls = r.get("tls", {}) or {}
        proxy = {**base, "type": "hysteria", "auth-str": r.get("auth_str", ""),
                "up": f"{r.get('up_mbps',10)} Mbps", "down": f"{r.get('down_mbps',50)} Mbps",
                "sni": r_tls.get("server_name", n.server)}
        if r_tls.get("insecure"):
            proxy["skip-cert-verify"] = True
        return proxy

    if t == "tuic":
        r_tls = r.get("tls", {}) or {}
        proxy = {**base, "type": "tuic", "uuid": r.get("uuid", ""),
                "password": r.get("password", ""),
                "sni": r_tls.get("server_name", n.server),
                "congestion-controller": r.get("congestion_control", "bbr"),
                "alpn": r_tls.get("alpn", ["h3"]),
                "udp-relay-mode": "native"}
        if r_tls.get("insecure"):
            proxy["skip-cert-verify"] = True
        return proxy

    if t == "anytls":
        r_tls = r.get("tls", {}) or {}
        proxy = {**base, "type": "anytls", "password": r.get("password", ""),
                "sni": r_tls.get("server_name", n.server)}
        if r_tls.get("insecure"):
            proxy["skip-cert-verify"] = True
        return proxy

    if t == "socks":
        proxy = {**base, "type": "socks5", "udp": True}
        if r.get("username"):
            proxy["username"] = r["username"]
            proxy["password"] = r.get("password", "")
        return proxy

    if t == "http":
        proxy = {**base, "type": "http"}
        if r.get("username"):
            proxy["username"] = r["username"]
            proxy["password"] = r.get("password", "")
        if r.get("tls", {}).get("enabled"):
            proxy["tls"] = True
            if r["tls"].get("insecure"):
                proxy["skip-cert-verify"] = True
        return proxy

    return None


# ============================================================
# sing-box outbound（仅输出 sing-box 支持的协议）
# ============================================================

_SINGBOX_OUTBOUND_TYPES = frozenset({
    "vmess", "vless", "trojan", "shadowsocks", "hysteria",
    "hysteria2", "tuic", "anytls", "socks", "http",
})


def node_to_singbox(n: Node) -> dict[str, Any] | None:
    """把内部 Node 转成 sing-box outbound；sing-box 不支持的协议返回 None。"""
    if n.type not in _SINGBOX_OUTBOUND_TYPES:
        return None
    raw_tp = n.raw.get("transport")
    if isinstance(raw_tp, dict):
        tp_type = raw_tp.get("type")
        if tp_type == "http":
            # Clash http-opts 的 HTTP/1.1 传输 sing-box 无法表达，显式跳过
            return None
    ob = n.to_singbox()
    if n.type == "vless":
        flow = ob.get("flow")
        if isinstance(flow, str) and flow.startswith("xtls-rprx-vision") and flow != "xtls-rprx-vision":
            ob["flow"] = "xtls-rprx-vision"
        elif flow and flow != "xtls-rprx-vision":
            ob.pop("flow", None)
        tls = ob.get("tls")
        if isinstance(tls, dict) and isinstance(tls.get("reality"), dict):
            utls = tls.get("utls")
            if not isinstance(utls, dict) or not utls.get("fingerprint"):
                tls["utls"] = {"enabled": True, "fingerprint": "chrome"}
    tp = ob.get("transport")
    if isinstance(tp, dict):
        tp_type = tp.get("type")
        if tp_type == "h2":
            converted: dict[str, Any] = {"type": "http", "path": tp.get("path", "/")}
            hosts = tp.get("host")
            if hosts:
                converted["host"] = list(hosts) if isinstance(hosts, list) else [hosts]
            ob["transport"] = converted
        elif tp_type == "httpupgrade":
            upgraded = dict(tp)
            host = _transport_host(tp)
            if host:
                upgraded["host"] = host
            ob["transport"] = upgraded
    return ob


# ============================================================
# 完整文件生成
# ============================================================

def write_outputs(
    nodes: list[Node],
    output_dir: str,
    prefix: str = "nodes",
    repo_path: str | None = None,
    flag_map: dict[str, str] | None = None,
    branch: str = "main",
    mode: str = "full",
) -> int:
    """生成订阅文件，不修改传入节点。

    mode=full 生成 json/yaml/txt/urls/converter；mode=light 只生成 txt/urls/converter。
    """
    import os
    os.makedirs(output_dir, exist_ok=True)

    nodes = _prepare_nodes(nodes, flag_map)

    # 1) URL 列表
    urls = [u for n in nodes if (u := node_to_url(n))]
    atomic_write(f"{output_dir}/{prefix}.urls", "\n".join(urls) + "\n")

    # 2) base64 订阅
    b64 = base64.b64encode("\n".join(urls).encode()).decode()
    atomic_write(f"{output_dir}/{prefix}.txt", b64)

    if mode == "light":
        repo_path = repo_path or "LeilaoMi/AutoMergePublicNodes-Optimized"
        sub_url = f"https://cdn.jsdelivr.net/gh/{repo_path}@{branch}/output/{prefix}.txt"
        generate_converter_links(sub_url, output_dir, prefix)
        return len(urls)

    # 3) Clash YAML — 带完整 DNS + 分流规则 + 按地区分组
    # 一次遍历，同时构建 proxies 列表和 node→proxy 映射
    proxies = []
    node_proxy_pairs: list[tuple[Node, dict]] = []
    for n in nodes:
        p = node_to_clash(n)
        if p is not None:
            proxies.append(p)
            node_proxy_pairs.append((n, p))

    # 按地区分组
    region_groups: dict[str, list[str]] = {}
    for n, p in node_proxy_pairs:
        region = _extract_region(p["name"], n.server, flag_map)
        region_groups.setdefault(region, []).append(p["name"])

    # 只有 ≥2 节点的地区才建 url-test group
    valid_regions = {k: v for k, v in region_groups.items() if len(v) >= 2}

    proxy_group_defs = [
        {"name": "🚀 Proxy", "type": "select",
         "proxies": ["♻️ Auto"] + sorted(valid_regions.keys()) + [p["name"] for p in proxies]},
        {"name": "♻️ Auto", "type": "url-test",
         "proxies": [p["name"] for p in proxies],
         "url": "https://www.gstatic.com/generate_204", "interval": 600},
    ]
    for region_name in sorted(valid_regions.keys()):
        proxy_group_defs.append({
            "name": region_name, "type": "url-test",
            "proxies": valid_regions[region_name],
            "url": "https://www.gstatic.com/generate_204", "interval": 600,
        })

    clash = {
        "mixed-port": 7890,
        "allow-lan": False,
        "mode": "rule",
        # 声明 skip-cert-verify 只在真实 insecure 节点上写出，旧版产物没有此标记
        CLASH_INSECURE_EXPLICIT_KEY: True,
        "proxies": proxies,
        "proxy-groups": proxy_group_defs,
        "dns": {
            "enable": True,
            "enhanced-mode": "fake-ip",
            "fake-ip-range": "198.18.0.1/16",
            "nameserver": ["https://223.5.5.5/dns-query", "https://114.114.114.114/dns-query"],
            "fallback": ["https://1.1.1.1/dns-query", "https://dns.google/dns-query"],
            "fallback-filter": {"geoip": True, "geoip-code": "CN"},
        },
        "tun": {
            "enable": True,
            "stack": "system",
            "dns-hijack": ["any:53"],
            "auto-route": True,
            "auto-detect-interface": True,
        },
        "rules": [
            "GEOSITE,category-ads-all,REJECT",
            "GEOSITE,cn,DIRECT",
            "GEOIP,CN,DIRECT",
            "GEOSITE,geolocation-!cn,🚀 Proxy",
            "MATCH,🚀 Proxy",
        ],
    }
    atomic_write(f"{output_dir}/{prefix}.yaml",
                 yaml.dump(clash, Dumper=_ClashDumper, allow_unicode=True, sort_keys=False))

    # 4) sing-box JSON (Karing 直接导入) — sing-box 1.14 新格式
    node_outbounds: list[dict[str, Any]] = []
    sb_nodes: list[Node] = []
    for n in nodes:
        ob = node_to_singbox(n)
        if ob is not None:
            node_outbounds.append(ob)
            sb_nodes.append(n)
    outbounds_list = [n.tag for n in sb_nodes]

    # sing-box 按地区分组
    sb_region_groups: dict[str, list[str]] = {}
    for n in sb_nodes:
        region = _extract_region(n.tag, n.server, flag_map)
        sb_region_groups.setdefault(region, []).append(n.tag)

    sb_valid_regions = {k: v for k, v in sb_region_groups.items() if len(v) >= 2}

    sb_outbounds: list[dict[str, Any]] = [
        {
            "type": "selector",
            "tag": "proxy",
            "outbounds": ["♻️ Auto"] + sorted(sb_valid_regions.keys()) + outbounds_list,
            "default": outbounds_list[0] if outbounds_list else "♻️ Auto",
        },
        {
            "type": "urltest",
            "tag": "♻️ Auto",
            "outbounds": outbounds_list,
            "url": "https://www.gstatic.com/generate_204",
            "interval": "600s",
        },
    ]
    for region_name in sorted(sb_valid_regions.keys()):
        sb_outbounds.append({
            "type": "urltest",
            "tag": region_name,
            "outbounds": sb_valid_regions[region_name],
            "url": "https://www.gstatic.com/generate_204",
            "interval": "600s",
        })

    sb_outbounds.extend(node_outbounds)
    sb_outbounds.append({"type": "direct", "tag": "direct"})

    singbox = {
        "log": {"level": "info"},
        "dns": {
            "servers": [
                {"type": "https", "tag": "dns-proxy", "server": "1.1.1.1", "detour": "proxy"},
                {"type": "https", "tag": "dns-direct", "server": "223.5.5.5"},
            ],
            "final": "dns-proxy",
            "strategy": "prefer_ipv4",
        },
        "inbounds": [
            {"type": "mixed", "tag": "mixed-in", "listen": "127.0.0.1", "listen_port": 2080},
        ],
        "outbounds": sb_outbounds,
        "route": {
            "rules": [
                {"rule_set": "geosite-cn", "outbound": "direct"},
                {"rule_set": "geoip-cn", "outbound": "direct"},
                {"rule_set": "geosite-geolocation-!cn", "outbound": "proxy"},
            ],
            "rule_set": [
                {"tag": "geosite-cn", "type": "remote", "format": "binary", "url": "https://cdn.jsdelivr.net/gh/SagerNet/sing-geosite@rule-set/geosite-cn.srs", "download_detour": "direct"},
                {"tag": "geoip-cn", "type": "remote", "format": "binary", "url": "https://cdn.jsdelivr.net/gh/SagerNet/sing-geoip@rule-set/geoip-cn.srs", "download_detour": "direct"},
                {"tag": "geosite-geolocation-!cn", "type": "remote", "format": "binary", "url": "https://cdn.jsdelivr.net/gh/SagerNet/sing-geosite@rule-set/geosite-geolocation-!cn.srs", "download_detour": "direct"},
            ],
            "final": "proxy",
            "auto_detect_interface": True,
            "default_domain_resolver": {"server": "dns-direct"},
        },
    }
    # 大文件(>1000节点)用紧凑格式减小体积, 小文件保留可读性
    if len(nodes) > 1000:
        json_str = json.dumps(singbox, ensure_ascii=False, separators=(",", ":"))
    else:
        json_str = json.dumps(singbox, ensure_ascii=False, indent=2)
    atomic_write(f"{output_dir}/{prefix}.json", json_str)

    # 5) 订阅转换链接（基于 jsdelivr CDN）
    repo_path = repo_path or "LeilaoMi/AutoMergePublicNodes-Optimized"
    sub_url = f"https://cdn.jsdelivr.net/gh/{repo_path}@{branch}/output/{prefix}.txt"
    generate_converter_links(sub_url, output_dir, prefix)

    return len(urls)


# ============================================================
# P0: 分块输出 — 将节点按 chunk_size 拆分为多个 txt 文件
# ============================================================

def write_chunked_outputs(
    nodes: list[Node],
    output_dir: str,
    prefix: str = "verified",
    repo_path: str | None = None,
    branch: str = "main",
    chunk_size: int = 100,
    flag_map: dict[str, str] | None = None,
) -> int:
    """将节点按 chunk_size 拆分，输出 {prefix}_1.txt ~ {prefix}_N.txt。

    每个文件是独立的 base64 订阅，可单独导入客户端。
    """
    import os
    chunk_dir = os.path.join(output_dir, "chunks")
    os.makedirs(chunk_dir, exist_ok=True)

    prepared = _prepare_nodes(nodes, flag_map)
    urls = [u for n in prepared if (u := node_to_url(n))]

    # 先清理旧文件：即使本轮没有可导出 URL，也不能残留上一轮分块
    import glob
    for old in glob.glob(os.path.join(chunk_dir, f"{prefix}_*.txt")):
        os.remove(old)

    if not urls:
        return 0

    total_chunks = 0
    for i in range(0, len(urls), chunk_size):
        chunk_urls = urls[i:i + chunk_size]
        chunk_num = i // chunk_size + 1
        b64 = base64.b64encode("\n".join(chunk_urls).encode()).decode()
        path = os.path.join(chunk_dir, f"{prefix}_{chunk_num}.txt")
        atomic_write(path, b64)
        total_chunks += 1

    return total_chunks


# ============================================================
# P1: 协议分文件输出 — 按协议类型分文件输出
# ============================================================

def write_protocol_outputs(
    nodes: list[Node],
    output_dir: str,
    prefix: str = "verified",
    repo_path: str | None = None,
    branch: str = "main",
    flag_map: dict[str, str] | None = None,
) -> int:
    """按协议类型分文件输出 base64 订阅。

    输出到 output/by_protocol/{prefix}_{protocol}.txt
    """
    import os
    proto_dir = os.path.join(output_dir, "by_protocol")
    os.makedirs(proto_dir, exist_ok=True)

    prepared = _prepare_nodes(nodes, flag_map)

    # 按协议分组
    proto_groups: dict[str, list[str]] = {}
    for n in prepared:
        url = node_to_url(n)
        if url:
            proto_groups.setdefault(n.type, []).append(url)

    # 清理旧文件
    import glob
    for old in glob.glob(os.path.join(proto_dir, f"{prefix}_*.txt")):
        os.remove(old)

    count = 0
    for proto, urls in sorted(proto_groups.items()):
        b64 = base64.b64encode("\n".join(urls).encode()).decode()
        path = os.path.join(proto_dir, f"{prefix}_{proto}.txt")
        atomic_write(path, b64)
        count += 1

    return count

# 国旗 emoji → by_region 文件名
REGION_NAMES = {
    "HK": "香港", "TW": "台湾", "JP": "日本", "KR": "韩国", "SG": "新加坡", "US": "美国",
    "CA": "加拿大", "GB": "英国", "FR": "法国", "DE": "德国", "NL": "荷兰", "RU": "俄罗斯",
    "TR": "土耳其", "MX": "墨西哥", "IN": "印度", "AU": "澳大利亚", "BR": "巴西", "IT": "意大利",
    "ES": "西班牙", "SE": "瑞典", "CH": "瑞士", "FI": "芬兰", "PL": "波兰", "UA": "乌克兰",
    "VN": "越南", "TH": "泰国", "MY": "马来西亚", "ID": "印度尼西亚", "PH": "菲律宾", "AE": "阿联酋",
}


def region_of_tag(tag: str) -> str:
    """从节点名开头的国旗 emoji 推出地区名；无法识别归入"其他"。"""
    chars = list(tag or "")
    if len(chars) >= 2 and all(0x1F1E6 <= ord(c) <= 0x1F1FF for c in chars[:2]):
        code = "".join(chr(ord(c) - 0x1F1E6 + ord("A")) for c in chars[:2])
        return REGION_NAMES.get(code, "其他")
    return "其他"


def write_region_outputs(nodes: list[Node], output_dir: str) -> int:
    """按地区分文件输出：output/by_region/{地区}.txt（base64）与 .urls（明文）。

    每轮先清空目录，避免上一轮的地区文件残留旧节点。
    """
    import glob
    import os
    region_dir = os.path.join(output_dir, "by_region")
    os.makedirs(region_dir, exist_ok=True)
    groups: dict[str, list[str]] = {}
    for n in _prepare_nodes(nodes):
        url = node_to_url(n)
        if url:
            groups.setdefault(region_of_tag(n.tag), []).append(url)
    for old in glob.glob(os.path.join(region_dir, "*")):
        if os.path.isfile(old):
            os.remove(old)
    for region, urls in sorted(groups.items()):
        text = "\n".join(urls)
        atomic_write(os.path.join(region_dir, f"{region}.urls"), text + "\n")
        atomic_write(os.path.join(region_dir, f"{region}.txt"), base64.b64encode(text.encode()).decode())
    return len(groups)

# 常用订阅转换后端
CONVERTERS = [
    ("sub-web",    "https://sub.xeton.dev/sub"),
    ("sub-cv",     "https://sub-cv.github.io/sub"),
    ("伴风订阅转换", "https://api.dler.io/sub"),
    ("sub-web-v4", "https://sub-webv4.vercel.app/sub"),
]

def generate_converter_links(sub_url: str, output_dir: str, prefix: str = "nodes"):
    """生成订阅转换器链接（用户可一键复制到客户端）"""
    encoded = quote(sub_url, safe="")
    targets = [
        ("Clash",       "clash"),
        ("ClashMeta",   "clashmeta"),
        ("sing-box",    "singbox"),
        ("V2Ray",       "v2ray"),
        ("Surge",       "surge"),
        ("Quantumult X","quanx"),
        ("Loon",        "loon"),
        ("Shadowrocket","shadowrocket"),
    ]
    lines = [
        "# 订阅转换链接",
        f"# 原始订阅: {sub_url}",
        "",
    ]
    for conv_name, conv_base in CONVERTERS:
        lines.append(f"## {conv_name}")
        for label, target in targets:
            link = f"{conv_base}?target={target}&url={encoded}"
            lines.append(f"  {label}: {link}")
        lines.append("")

    content = "\n".join(lines)
    path = f"{output_dir}/{prefix}.converter.md"
    atomic_write(path, content)
    return path


def _read_url_metadata(output_dir: str, prefix: str) -> list[Node]:
    """读取旧 .urls 里能解析出的节点，用于恢复 YAML 无法表达的字段与真实 insecure 状态。"""
    path = confine_path(output_dir) / f"{confine_prefix(prefix)}.urls"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return []
    nodes: list[Node] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        parsed = parse_content(line)
        if len(parsed) == 1:
            nodes.append(parsed[0])
    return nodes


def _transport_key(n: Node) -> tuple[Any, ...]:
    """传输层规范化签名，用于区分同端点同凭据但传输不同的节点。"""
    tp = n.raw.get("transport")
    if not isinstance(tp, dict) or not tp.get("type"):
        return ()
    tp_type = str(tp.get("type"))
    if tp_type == "ws":
        return (tp_type, str(tp.get("path", "/") or "/"), header_host(tp.get("headers")).lower())
    if tp_type == "httpupgrade":
        return (tp_type, str(tp.get("path", "/") or "/"), _transport_host(tp).lower())
    if tp_type == "grpc":
        return (tp_type, str(tp.get("service_name", "") or ""))
    if tp_type in ("h2", "http"):
        hosts = tp.get("host") or []
        host_list = [str(h).lower() for h in hosts] if isinstance(hosts, list) else [str(hosts).lower()]
        if tp_type == "h2" and not any(host_list):
            # URI 回读给缺省 h2 host 补 node.server（core/parser.py:_uri_transport / parse_vmess）
            host_list = [n.server.strip().lower().rstrip(".")]
        return (tp_type, str(tp.get("path", "/") or "/"), tuple(sorted(host_list)))
    return (tp_type,)


def _node_identity_key(n: Node) -> tuple[str, str, int, str, tuple[Any, ...]]:
    r = n.raw
    if n.type in ("vmess", "vless", "tuic"):
        cred = str(r.get("uuid", ""))
    else:
        cred = str(r.get("password", "") or r.get("auth_str", "") or "")
    return (n.type, n.server.strip().lower().rstrip("."), int(n.server_port), cred, _transport_key(n))


# 旧版链接生成器对这两个协议无条件拼 insecure=1（旧 all.urls 实测 hy2 441/441、hy 19/19），
# 其余协议的 insecure 与真实策略一致，所以只有它们需要区分。
LEGACY_UNCONDITIONAL_INSECURE_TYPES = frozenset({"hysteria", "hysteria2"})


def _url_insecure(n: Node, matched: Node | None, explicit_insecure: bool) -> bool:
    """.urls 里的 insecure 能否作为真实证书豁免。

    旧产物没有 x-insecure-explicit 标记时，hysteria/hysteria2 的 insecure=1 分不清是上游要求
    还是旧生成器写死的副作用，按需校验证书处理；其余协议与带标记的新产物照旧取 .urls。
    带标记的新产物找不到匹配记录时保留 YAML 自身的值；无标记旧产物仍关闭 insecure。
    """
    matched_tls = matched.raw.get("tls") if matched is not None else None
    if not isinstance(matched_tls, dict):
        if explicit_insecure:
            own_tls = n.raw.get("tls")
            return bool(isinstance(own_tls, dict) and own_tls.get("insecure", False))
        return False
    if explicit_insecure or n.type not in LEGACY_UNCONDITIONAL_INSECURE_TYPES:
        return bool(matched_tls.get("insecure", False))
    return False


def _apply_url_metadata(nodes: list[Node], url_nodes: list[Node], explicit_insecure: bool) -> None:
    """迁移旧 YAML 时以 .urls 为准修正 insecure，并恢复 SS 插件等 YAML 不写的字段。

    旧版 main 对所有 TLS 节点无条件写 skip-cert-verify: true，不能把它当成真实 insecure；
    .urls 里显式带上的 allowInsecure/insecure 才是真实值（hysteria/hysteria2 见 _url_insecure）。
    """
    by_tag: dict[str, list[Node]] = {}
    by_key: dict[tuple[str, str, int, str, tuple[Any, ...]], Node] = {}
    for u in url_nodes:
        by_tag.setdefault(u.tag, []).append(u)
        by_key.setdefault(_node_identity_key(u), u)
    for n in nodes:
        key = _node_identity_key(n)
        matched = next((cand for cand in by_tag.get(n.tag, []) if _node_identity_key(cand) == key), None)
        if matched is None:
            matched = by_key.get(key)
        tls = n.raw.get("tls")
        if isinstance(tls, dict) and tls.get("enabled"):
            tls = dict(tls)
            tls["insecure"] = _url_insecure(n, matched, explicit_insecure)
            n.raw["tls"] = tls
        if matched is not None and n.type == "shadowsocks" and matched.raw.get("plugin"):
            n.raw["plugin"] = matched.raw["plugin"]
            if matched.raw.get("plugin_opts"):
                n.raw["plugin_opts"] = matched.raw["plugin_opts"]


def regenerate_output_from_yaml(
    yaml_path: str,
    output_dir: str,
    prefix: str,
    repo_path: str | None = None,
    branch: str = "main",
) -> int:
    """用当前 parser + generator 从保留的 Clash YAML 重新生成一套当前格式产物。"""
    safe_yaml_path = confine_path(yaml_path, must_exist=True)
    out_dir = confine_path(output_dir)
    safe_prefix = confine_prefix(prefix)
    text = safe_yaml_path.read_text(encoding="utf-8")
    nodes, explicit_insecure = parse_clash_document(text)
    if not nodes:
        # 保留文件理应是 Clash 文档；其余格式退回通用解析，且不当作带标记的新产物
        nodes = parse_content(text)
    if not nodes:
        raise ValueError(f"no nodes parsed from {yaml_path}")
    _apply_url_metadata(nodes, _read_url_metadata(str(out_dir), safe_prefix), explicit_insecure)
    count = write_outputs(nodes, str(out_dir), prefix=safe_prefix, repo_path=repo_path, branch=branch)
    write_chunked_outputs(nodes, str(out_dir), prefix=safe_prefix, repo_path=repo_path, branch=branch, chunk_size=100)
    write_protocol_outputs(nodes, str(out_dir), prefix=safe_prefix, repo_path=repo_path, branch=branch)
    if safe_prefix == "global":
        write_region_outputs(nodes, str(out_dir))
    return count
