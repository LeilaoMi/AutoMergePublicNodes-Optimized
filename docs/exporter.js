// 浏览器端导出纯函数（不依赖 DOM / js-yaml），便于单测与复用。
// 输入是 js-yaml 解析 all.yaml 得到的 Clash proxy 对象。

const VMESS_SECURITY_METHODS = new Set(["auto", "none", "zero", "aes-128-gcm", "chacha20-poly1305"]);
const VLESS_FLOWS = new Set(["xtls-rprx-vision", "xtls-rprx-vision-udp443"]);
const SS_METHODS = new Set([
  "aes-128-gcm", "aes-192-gcm", "aes-256-gcm",
  "aes-128-cfb", "aes-192-cfb", "aes-256-cfb",
  "aes-128-ctr", "aes-192-ctr", "aes-256-ctr",
  "rc4-md5", "chacha20-ietf", "chacha20-ietf-poly1305",
  "xchacha20", "xchacha20-ietf-poly1305",
  "2022-blake3-aes-128-gcm", "2022-blake3-aes-256-gcm", "2022-blake3-chacha20-poly1305",
  "none",
]);
const SS_2022_KEY_BYTES = {
  "2022-blake3-aes-128-gcm": 16,
  "2022-blake3-aes-256-gcm": 32,
  "2022-blake3-chacha20-poly1305": 32,
};
const VALID_UTLS_FINGERPRINTS = new Set([
  "chrome", "firefox", "edge", "safari", "360", "qq", "ios", "android", "random", "randomized",
]);

function base64ByteLength(part) {
  if (typeof part !== "string" || !/^[A-Za-z0-9+/_-]+={0,2}$/.test(part)) return -1;
  try {
    const normalized = part.replace(/-/g, "+").replace(/_/g, "/");
    return atob(normalized + "=".repeat((4 - (normalized.length % 4)) % 4)).length;
  } catch (e) {
    return -1;
  }
}

function validRealityPublicKey(value) {
  return typeof value === "string" && value !== "" && base64ByteLength(value) === 32;
}

function validRealityShortId(value) {
  if (value == null || value === "") return true;
  return typeof value === "string" && value.length <= 16 && value.length % 2 === 0 && /^[0-9a-fA-F]+$/.test(value);
}

function normalizeFingerprint(fp, reality) {
  if (VALID_UTLS_FINGERPRINTS.has(fp)) return fp;
  if (reality) return "chrome";
  return "";
}

function valid2022Key(method, password) {
  const need = SS_2022_KEY_BYTES[method];
  for (const part of String(password ?? "").split(":")) {
    if (base64ByteLength(part) !== need) return false;
  }
  return true;
}

function isValidProxy(p) {
  if (!p || typeof p !== "object") return false;
  if (!p.server || typeof p.server !== "string") return false;
  const port = Number(p.port);
  if (!Number.isInteger(port) || port < 1 || port > 65535) return false;
  switch (p.type) {
    case "vmess":
      if (typeof p.cipher !== "string" || !VMESS_SECURITY_METHODS.has(p.cipher)) return false;
      return typeof p.uuid === "string" && p.uuid.trim() !== "";
    case "vless": {
      if (!(typeof p.uuid === "string" && p.uuid.trim() !== "")) return false;
      if (p.flow != null && p.flow !== "" && !(typeof p.flow === "string" && VLESS_FLOWS.has(p.flow))) return false;
      const reality = p["reality-opts"] || p.realityOpts;
      if (reality) {
        if (!validRealityPublicKey(reality["public-key"] || reality.publicKey)) return false;
        if (!validRealityShortId(reality["short-id"] ?? reality.shortId ?? "")) return false;
      }
      return true;
    }
    case "trojan":
      return typeof p.password === "string" && p.password !== "";
    case "ss":
      if (typeof p.cipher !== "string" || !SS_METHODS.has(p.cipher)) return false;
      if (typeof p.password !== "string" && p.password != null) return false;
      if (SS_2022_KEY_BYTES[p.cipher] != null) return valid2022Key(p.cipher, p.password);
      return true;
    case "hysteria2": {
      if (p.obfs) {
        const obfsPwd = p["obfs-password"] ?? p.obfsPassword;
        if (!obfsPwd) return false;
      }
      return true;
    }
    case "anytls":
      return typeof p.password === "string" && p.password !== "";
    case "ssr":
      return false; // sing-box 不支持 SSR，导出时显式跳过而不是制造悬空引用
    default:
      return ["hysteria", "tuic", "socks5", "socks", "http"].includes(p.type);
  }
}

function formatHost(server) {
  const host = String(server ?? "").trim();
  if (host.startsWith("[") && host.endsWith("]")) return host;
  if (host.includes(":")) return `[${host}]`;
  return host;
}

function getWsOpts(p) {
  return p["ws-opts"] || p.wsOpts || {};
}

function getGrpcOpts(p) {
  return p["grpc-opts"] || p.grpcOpts || {};
}

function getH2Opts(p) {
  return p["h2-opts"] || p.h2Opts || {};
}

function parseBool(value) {
  if (value === true) return true;
  if (typeof value === "string") return ["1", "true", "yes", "on"].includes(value.trim().toLowerCase());
  return false;
}

// 旧版 all.yaml 对所有 TLS 节点无条件写 skip-cert-verify: true，不能区分真实豁免。
// 新生成器只在真实 insecure 节点写该字段，并在顶层带显式标记；缺少标记时按不安全处理，忽略该字段。
export const INSECURE_EXPLICIT_KEY = "x-insecure-explicit";

export function clashDocumentProxies(doc) {
  const proxies = (doc && Array.isArray(doc.proxies)) ? doc.proxies : [];
  if (doc && doc[INSECURE_EXPLICIT_KEY] === true) return proxies;
  return proxies.map((p) => {
    if (!p || typeof p !== "object" || !Object.prototype.hasOwnProperty.call(p, "skip-cert-verify")) return p;
    const copy = { ...p };
    delete copy["skip-cert-verify"];
    return copy;
  });
}

// Clash network=http 使用 http-opts（HTTP/1.1），URI 与 sing-box 都无法表达
function isHttp1Transport(p) {
  return ["vmess", "vless", "trojan"].includes(p.type) && (p.network || "") === "http";
}

function wsHost(p) {
  const headers = getWsOpts(p).headers || {};
  return String(headers.Host ?? headers.host ?? headers.HOST ?? "");
}

function normalizeFlow(flow) {
  if (flow === "xtls-rprx-vision-udp443") return "xtls-rprx-vision";
  return flow;
}

// 返回 0/1 字节数组的 UTF-8 编码，避免 btoa 对 >U+00FF 字符抛错
function utf8Bytes(str) {
  return new TextEncoder().encode(String(str ?? ""));
}

function bytesToBase64(bytes) {
  let binary = "";
  const chunk = 0x8000;
  for (let i = 0; i < bytes.length; i += chunk) {
    binary += String.fromCharCode(...bytes.subarray(i, i + chunk));
  }
  return btoa(binary);
}

export function base64Utf8(str) {
  return bytesToBase64(utf8Bytes(str));
}

function toBase64UrlUnpadded(str) {
  return base64Utf8(str).replace(/\+/g, "-").replace(/\//g, "_").replace(/={1,2}$/, "");
}

function encodeRfc3986(value) {
  return encodeURIComponent(String(value ?? "")).replace(/[!'()*]/g, (c) => `%${c.charCodeAt(0).toString(16).toUpperCase()}`);
}

function queryString(params) {
  const sp = new URLSearchParams();
  for (const [key, value] of params) {
    if (value !== undefined && value !== null && value !== "") sp.set(key, String(value));
  }
  return sp.toString();
}

function parseUpDownMbps(value, fallback) {
  if (typeof value === "number" && Number.isFinite(value)) return value;
  const m = String(value ?? "").match(/(\d+(?:\.\d+)?)/);
  return m ? Number(m[1]) : fallback;
}

// Clash proxy → URI（V2Ray 通用订阅格式）
export function proxyToUri(p) {
  if (!isValidProxy(p) || isHttp1Transport(p)) return null;
  const name = encodeRfc3986(p.name ?? "");
  const host = formatHost(p.server);
  const port = p.port;
  const sni = p.servername || p.sni || "";
  const insecure = parseBool(p["skip-cert-verify"]);
  try {
    switch (p.type) {
      case "ss": {
        const userinfo = SS_2022_KEY_BYTES[p.cipher] != null
          ? `${encodeRfc3986(p.cipher)}:${encodeRfc3986(p.password ?? "")}`
          : toBase64UrlUnpadded(`${p.cipher}:${p.password ?? ""}`);
        let out = `ss://${userinfo}@${host}:${port}`;
        if (typeof p.plugin === "string" && p.plugin) out += `?plugin=${encodeRfc3986(p.plugin)}`;
        return `${out}#${name}`;
      }
      case "vmess": {
        const network = p.network || "tcp";
        const obj = {
          v: "2",
          ps: p.name,
          add: p.server,
          port: String(port),
          id: p.uuid,
          aid: String(p.alterId || 0),
          scy: p.cipher || "auto",
          net: network,
          type: "none",
          host: "",
          path: "",
          tls: p.tls ? "tls" : "",
          sni: p.tls ? sni : "",
        };
        if (p.tls && insecure) obj.allowInsecure = true;
        if (network === "ws" || network === "httpupgrade") {
          const ws = getWsOpts(p);
          const upgrade = network === "httpupgrade" || Boolean(ws["v2ray-http-upgrade"]);
          obj.net = upgrade ? "httpupgrade" : "ws";
          obj.host = wsHost(p);
          obj.path = ws.path || "/";
        } else if (network === "grpc") {
          obj.path = getGrpcOpts(p)["grpc-service-name"] || getGrpcOpts(p).grpcServiceName || "";
        } else if (network === "h2") {
          const h2 = getH2Opts(p);
          const hosts = Array.isArray(h2.host) ? h2.host : (h2.host ? [h2.host] : []);
          obj.host = hosts.join(",");
          obj.path = h2.path || "/";
        }
        return `vmess://${base64Utf8(JSON.stringify(obj))}`;
      }
      case "vless": {
        const params = [];
        const network = p.network || "tcp";
        if (!p.network && p["reality-opts"]) {
          // 无显式 network 的 reality/tcp 节点
        }
        if (network === "ws" || network === "httpupgrade") {
          const ws = getWsOpts(p);
          const upgrade = network === "httpupgrade" || Boolean(ws["v2ray-http-upgrade"]);
          params.push(["type", upgrade ? "httpupgrade" : "ws"]);
          params.push(["host", wsHost(p)]);
          params.push(["path", ws.path || "/"]);
        } else if (network === "grpc") {
          const g = getGrpcOpts(p);
          params.push(["type", "grpc"]);
          params.push(["serviceName", g["grpc-service-name"] || g.grpcServiceName || ""]);
        } else if (network === "h2") {
          const h2 = getH2Opts(p);
          const hosts = Array.isArray(h2.host) ? h2.host : (h2.host ? [h2.host] : []);
          params.push(["type", "http"]);
          params.push(["path", h2.path || "/"]);
          params.push(["host", hosts.join(",")]);
        } else {
          params.push(["type", network]);
        }
        const reality = p["reality-opts"] || p.realityOpts;
        if (reality) {
          params.push(["security", "reality"]);
          params.push(["pbk", reality["public-key"] || reality.publicKey || ""]);
          params.push(["sid", reality["short-id"] || reality.shortId || ""]);
          params.push(["fp", normalizeFingerprint(p["client-fingerprint"], true)]);
          params.push(["sni", sni]);
        } else if (p.tls) {
          params.push(["security", "tls"]);
          if (sni) params.push(["sni", sni]);
          const fp = normalizeFingerprint(p["client-fingerprint"], false);
          if (fp) params.push(["fp", fp]);
          if (insecure) params.push(["allowInsecure", "1"]);
        }
        if (p.flow) params.push(["flow", normalizeFlow(p.flow)]);
        return `vless://${encodeRfc3986(p.uuid)}@${host}:${port}?${queryString(params)}#${name}`;
      }
      case "trojan": {
        const params = [];
        const network = p.network || "tcp";
        if (network === "ws" || network === "httpupgrade") {
          const ws = getWsOpts(p);
          const upgrade = network === "httpupgrade" || Boolean(ws["v2ray-http-upgrade"]);
          params.push(["type", upgrade ? "httpupgrade" : "ws"]);
          params.push(["host", wsHost(p)]);
          params.push(["path", ws.path || "/"]);
        } else if (network === "grpc") {
          const g = getGrpcOpts(p);
          params.push(["type", "grpc"]);
          params.push(["serviceName", g["grpc-service-name"] || g.grpcServiceName || ""]);
        } else if (network === "h2") {
          const h2 = getH2Opts(p);
          const hosts = Array.isArray(h2.host) ? h2.host : (h2.host ? [h2.host] : []);
          params.push(["type", "http"]);
          params.push(["path", h2.path || "/"]);
          params.push(["host", hosts.join(",")]);
        }
        if (sni) params.push(["sni", sni]);
        if (insecure) params.push(["allowInsecure", "1"]);
        return `trojan://${encodeRfc3986(p.password)}@${host}:${port}?${queryString(params)}#${name}`;
      }
      case "hysteria2": {
        const params = [];
        if (sni) params.push(["sni", sni]);
        if (insecure) params.push(["insecure", "1"]);
        if (p.obfs) params.push(["obfs", p.obfs]);
        const obfsPwd = p["obfs-password"] ?? p.obfsPassword;
        if (obfsPwd) params.push(["obfs-password", obfsPwd]);
        const auth = encodeRfc3986(p.password || p.auth || "");
        return `hysteria2://${auth}@${host}:${port}?${queryString(params)}#${name}`;
      }
      case "hysteria": {
        const params = [
          ["auth", p["auth-str"] || p.auth || ""],
          ["peer", sni],
          ["upmbps", String(parseUpDownMbps(p.up, 10))],
          ["downmbps", String(parseUpDownMbps(p.down, 50))],
        ];
        if (p.obfs) params.push(["obfs", typeof p.obfs === "string" ? p.obfs : ""]);
        if (insecure) params.push(["insecure", "1"]);
        return `hysteria://${host}:${port}?${queryString(params)}#${name}`;
      }
      case "tuic": {
        const params = [];
        if (sni) params.push(["sni", sni]);
        if (p.alpn) params.push(["alpn", Array.isArray(p.alpn) ? p.alpn.join(",") : p.alpn]);
        params.push(["congestion_control", p["congestion-controller"] || p.congestionController || "bbr"]);
        if (insecure) params.push(["insecure", "1"]);
        return `tuic://${encodeRfc3986(p.uuid)}:${encodeRfc3986(p.password || "")}@${host}:${port}?${queryString(params)}#${name}`;
      }
      case "anytls": {
        const params = [];
        if (sni) params.push(["sni", sni]);
        if (insecure) params.push(["insecure", "1"]);
        return `anytls://${encodeRfc3986(p.password || "")}@${host}:${port}?${queryString(params)}#${name}`;
      }
      case "socks5":
      case "socks": {
        const auth = p.username ? `${encodeRfc3986(p.username)}:${encodeRfc3986(p.password || "")}@` : "";
        return `socks5://${auth}${host}:${port}#${name}`;
      }
      case "http": {
        const auth = p.username ? `${encodeRfc3986(p.username)}:${encodeRfc3986(p.password || "")}@` : "";
        const params = [];
        if (p.tls && insecure) params.push(["allowInsecure", "1"]);
        const qs = params.length ? `?${queryString(params)}` : "";
        return `${p.tls ? "https" : "http"}://${auth}${host}:${port}${qs}#${name}`;
      }
      default:
        return null;
    }
  } catch (e) {
    return null;
  }
}

export function buildBase64WithStats(proxies) {
  const uris = [];
  let skipped = 0;
  for (const p of proxies) {
    const uri = proxyToUri(p);
    if (uri) uris.push(uri);
    else skipped += 1;
  }
  return { text: base64Utf8(uris.join("\n")), count: uris.length, skipped };
}

export function buildBase64(proxies) {
  return buildBase64WithStats(proxies).text;
}

// Clash proxy → sing-box outbound
export function proxyToSingbox(p) {
  if (!isValidProxy(p) || isHttp1Transport(p)) return null;
  const typeMap = { ss: "shadowsocks", socks5: "socks", socks: "socks" };
  const obType = typeMap[p.type] || p.type;
  const base = {
    type: obType,
    tag: String(p.name || `${p.type}-${p.server}`),
    server: p.server,
    server_port: Number(p.port),
  };

  const tlsFor = (required = false) => {
    const reality = p["reality-opts"] || p.realityOpts;
    const enabled = required || Boolean(p.tls) || Boolean(reality);
    if (!enabled) return undefined;
    const t = { enabled: true };
    const sni = p.servername || p.sni || p.server_name;
    if (sni) t.server_name = String(sni);
    else if (required) t.server_name = String(p.server);
    if (parseBool(p["skip-cert-verify"])) t.insecure = true;
    if (p.alpn) t.alpn = Array.isArray(p.alpn) ? [...p.alpn] : [String(p.alpn)];
    if (reality) {
      t.reality = {
        enabled: true,
        public_key: String(reality["public-key"] || reality.publicKey || ""),
        short_id: String(reality["short-id"] || reality.shortId || ""),
      };
    }
    const fp = normalizeFingerprint(p["client-fingerprint"], Boolean(reality));
    if (fp) t.utls = { enabled: true, fingerprint: String(fp) };
    return t;
  };

  const transport = () => {
    const network = p.network || "";
    if (network === "ws") {
      const ws = getWsOpts(p);
      const host = wsHost(p);
      if (ws["v2ray-http-upgrade"]) {
        return { type: "httpupgrade", path: String(ws.path || "/"), ...(host ? { host } : {}) };
      }
      return { type: "ws", path: String(ws.path || "/"), ...(host ? { headers: { Host: host } } : {}) };
    }
    if (network === "httpupgrade") {
      const ws = getWsOpts(p);
      const host = wsHost(p);
      return { type: "httpupgrade", path: String(ws.path || "/"), ...(host ? { host } : {}) };
    }
    if (network === "grpc") {
      const g = getGrpcOpts(p);
      return { type: "grpc", service_name: String(g["grpc-service-name"] || g.grpcServiceName || "") };
    }
    if (network === "h2") {
      const h2 = getH2Opts(p);
      const hosts = Array.isArray(h2.host) ? h2.host.map(String) : (h2.host ? [String(h2.host)] : []);
      return { type: "http", path: String(h2.path || "/"), host: hosts };
    }
    return undefined;
  };

  const withOptional = (baseObj, key, value) => (value ? { ...baseObj, [key]: value } : baseObj);
  try {
    switch (p.type) {
      case "ss":
        return { ...base, method: p.cipher, password: p.password ?? "" };
      case "vmess":
        return withOptional(
          withOptional(
            { ...base, uuid: p.uuid, security: p.cipher || "auto", alter_id: Number(p.alterId || 0) },
            "tls", tlsFor(),
          ),
          "transport", transport(),
        );
      case "vless": {
        let ob = { ...base, uuid: p.uuid };
        if (p.flow) ob.flow = normalizeFlow(p.flow);
        ob = withOptional(ob, "tls", tlsFor());
        ob = withOptional(ob, "transport", transport());
        return ob;
      }
      case "trojan":
        return withOptional({ ...base, password: p.password ?? "", tls: tlsFor(true) }, "transport", transport());
      case "hysteria2": {
        const ob = { ...base, password: p.password || p.auth || "", tls: tlsFor(true) };
        const obfsPwd = p["obfs-password"] ?? p.obfsPassword;
        if (p.obfs) ob.obfs = { type: String(p.obfs), password: String(obfsPwd || "") };
        return ob;
      }
      case "hysteria": {
        const ob = {
          ...base,
          auth_str: p["auth-str"] || p.auth || "",
          up_mbps: parseUpDownMbps(p.up, 10),
          down_mbps: parseUpDownMbps(p.down, 50),
          tls: tlsFor(true),
        };
        if (typeof p.obfs === "string" && p.obfs) ob.obfs = p.obfs;
        return ob;
      }
      case "tuic":
        return {
          ...base,
          uuid: p.uuid,
          password: p.password ?? "",
          congestion_control: p["congestion-controller"] || p.congestionController || "bbr",
          tls: tlsFor(true),
        };
      case "anytls":
        return { ...base, password: p.password ?? "", tls: tlsFor(true) };
      case "socks5":
      case "socks": {
        const ob = { ...base, version: "5" };
        if (p.username) {
          ob.username = p.username;
          ob.password = p.password ?? "";
        }
        return ob;
      }
      case "http": {
        const ob = { ...base };
        if (p.username) {
          ob.username = p.username;
          ob.password = p.password ?? "";
        }
        const tls = tlsFor();
        if (tls) ob.tls = tls;
        return ob;
      }
      default:
        return null;
    }
  } catch (e) {
    return null;
  }
}

export function buildSingboxConfig(proxies) {
  const nodeOutbounds = [];
  let skipped = 0;
  const selectorTag = "🚀 节点选择";
  const usedTags = new Set([selectorTag, "direct", "block"]);
  for (const p of proxies) {
    const ob = proxyToSingbox(p);
    if (!ob) {
      skipped += 1;
      continue;
    }
    const baseTag = String(ob.tag || ob.type);
    let tag = baseTag;
    let idx = 2;
    while (usedTags.has(tag)) tag = `${baseTag}#${idx++}`;
    usedTags.add(tag);
    ob.tag = tag;
    nodeOutbounds.push(ob);
  }
  const nodeTags = nodeOutbounds.map((ob) => ob.tag);
  const selector = {
    type: "selector",
    tag: selectorTag,
    outbounds: nodeTags.length ? nodeTags : ["direct"],
    default: nodeTags.length ? nodeTags[0] : "direct",
  };
  const outbounds = [selector, ...nodeOutbounds, { type: "direct", tag: "direct" }, { type: "block", tag: "block" }];
  return {
    config: { log: { level: "info" }, outbounds, route: { final: selectorTag } },
    exported: nodeOutbounds.length,
    skipped,
  };
}

export function buildSingboxExport(proxies) {
  const built = buildSingboxConfig(proxies);
  return {
    json: JSON.stringify(built.config, null, 2),
    exported: built.exported,
    skipped: built.skipped,
  };
}

export function buildSingboxJson(proxies) {
  return buildSingboxExport(proxies).json;
}

// 名称里的大写 CC(2-3 字母,如 US- / HK / JP_ )
const CC_REGEX = /(?:^|[\s\-_|])((?:HK|TW|JP|KR|SG|US|CA|GB|UK|FR|DE|NL|RU|UA|IN|AU|TR|BR|ID|TH|VN|PH|MY|IR|AR|MX|IT|ES|SE|CH|FI|NO|DK|PL|CZ|HU|RO|BG|EG|ZA|NG|AE|IL|KZ|MN|KH|LA|LK|BD|PK|QA|KW|SA|OM|JO|LB))(?:[\s\-_|]|$)/;

export function extractRegion(proxy) {
  const name = (proxy && proxy.name) || "";
  // 1) 任意国旗 emoji 前缀（区域指示符 U+1F1E6..U+1F1FF → 两字母国家代码）
  const cp0 = name.codePointAt(0) || 0;
  const cp1 = name.codePointAt(2) || 0;
  if (cp0 >= 0x1F1E6 && cp0 <= 0x1F1FF && cp1 >= 0x1F1E6 && cp1 <= 0x1F1FF) {
    return String.fromCharCode(65 + cp0 - 0x1F1E6) + String.fromCharCode(65 + cp1 - 0x1F1E6);
  }
  // 2) 名称中的大写 CC
  const m = name.match(CC_REGEX);
  if (m) return m[1];
  return "?";
}

export function classifySource(source) {
  if (source.ok && (source.nodes || 0) > 0) return "ok";
  if (source.consecutive_dead >= 3) return "dead";
  return "dying";
}

// 批次总超时（overall-timeout）只是保留历史计数，不是新增失败证据，不进入禁用建议
export function isDeadCandidate(source) {
  return (source.consecutive_dead || 0) >= 3 && source.error !== "overall-timeout";
}
