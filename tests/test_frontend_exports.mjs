import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

import {
  proxyToUri,
  buildBase64,
  buildBase64WithStats,
  proxyToSingbox,
  buildSingboxExport,
  buildSingboxJson,
  clashDocumentProxies,
} from "../docs/exporter.js";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

function findSingbox() {
  // 只认显式路径与仓库内固定位置，不通过 PATH 解析可执行文件。
  const candidates = [process.env.SINGBOX_BIN, path.join(ROOT, "sing-box"), path.join(ROOT, "bin/sing-box")];
  for (const p of candidates) {
    if (p && fs.existsSync(p)) return p;
  }
  return null;
}

function decodeBase64Utf8(b64) {
  return Buffer.from(b64, "base64").toString("utf8");
}

const VLESS_WS = {
  name: "🇭🇰 vless ws 香港",
  type: "vless",
  server: "2001:db8::10",
  port: 443,
  uuid: "11111111-1111-1111-1111-111111111111",
  tls: true,
  servername: "ws.example.com",
  "skip-cert-verify": true,
  network: "ws",
  "ws-opts": { path: "/ws", headers: { Host: "cdn.example.com" } },
};

const VLESS_GRPC = {
  name: "vless-grpc",
  type: "vless",
  server: "g.example.com",
  port: 443,
  uuid: "22222222-2222-2222-2222-222222222222",
  tls: true,
  servername: "g.example.com",
  flow: "xtls-rprx-vision",
  network: "grpc",
  "grpc-opts": { "grpc-service-name": "svc" },
};

const VLESS_REALITY = {
  name: "vless-reality",
  type: "vless",
  server: "r.example.com",
  port: 443,
  uuid: "33333333-3333-3333-3333-333333333333",
  tls: true,
  servername: "www.apple.com",
  "client-fingerprint": "chrome",
  "reality-opts": {
    "public-key": "Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA",
    "short-id": "9de0781494911ff3",
  },
};

const VLESS_H2 = {
  name: "vless-h2",
  type: "vless",
  server: "h2.example.com",
  port: 443,
  uuid: "44444444-4444-4444-4444-444444444444",
  tls: true,
  servername: "h2.example.com",
  network: "h2",
  "h2-opts": { path: "/h2", host: ["h2.example.com"] },
};

const VLESS_HTTPUPGRADE = {
  name: "vless-httpupgrade",
  type: "vless",
  server: "hu.example.com",
  port: 443,
  uuid: "55555555-5555-5555-5555-555555555555",
  tls: true,
  servername: "hu.example.com",
  network: "httpupgrade",
  "ws-opts": { path: "/upgrade", headers: { Host: "hu.example.com" } },
};

const VMESS_WS = {
  name: "香港🇭🇰 vmess",
  type: "vmess",
  server: "v.example.com",
  port: 443,
  uuid: "66666666-6666-6666-6666-666666666666",
  alterId: 0,
  cipher: "auto",
  tls: true,
  servername: "v.example.com",
  network: "ws",
  "ws-opts": { path: "/v", headers: { Host: "v.example.com" } },
};

const TROJAN_WS = {
  name: "trojan-ws",
  type: "trojan",
  server: "2001:db8::10",
  port: 443,
  password: "p/<[#]@:?&=+'",
  sni: "t.example.com",
  "skip-cert-verify": true,
  network: "ws",
  "ws-opts": { path: "/t", headers: { Host: "t.example.com" } },
};

const SS = {
  name: "ss-日本語",
  type: "ss",
  server: "ss.example.com",
  port: 8388,
  cipher: "aes-256-gcm",
  password: "ss-pass",
};

const SOCKS5 = {
  name: "socks5-节点",
  type: "socks5",
  server: "2001:db8::20",
  port: 1080,
  username: "u/name",
  password: "p@ss:word",
};

const HY2 = {
  name: "hy2-节点",
  type: "hysteria2",
  server: "hy2.example.com",
  port: 443,
  password: "a/b=c==",
  sni: "hy2.example.com",
  "skip-cert-verify": true,
  obfs: "salamander",
  "obfs-password": "obfs/pw",
};

const HY1 = {
  name: "hy1-node",
  type: "hysteria",
  server: "hy1.example.com",
  port: 443,
  "auth-str": "auth-token",
  up: "10 Mbps",
  down: "50 Mbps",
  sni: "hy1.example.com",
};

const TUIC = {
  name: "tuic-节点",
  type: "tuic",
  server: "tuic.example.com",
  port: 443,
  uuid: "77777777-7777-7777-7777-777777777777",
  password: "tuic/pass",
  sni: "tuic.example.com",
  "congestion-controller": "bbr",
  alpn: ["h3"],
  "skip-cert-verify": true,
};

const ANYTLS = {
  name: "anytls-节点",
  type: "anytls",
  server: "anytls.example.com",
  port: 443,
  password: "any/pass",
  sni: "anytls.example.com",
  "skip-cert-verify": true,
};

const HTTP_TLS = {
  name: "http-tls",
  type: "http",
  server: "http.example.com",
  port: 443,
  tls: true,
  "skip-cert-verify": true,
  username: "u",
  password: "p",
};

const SSR = {
  name: "ssr-unsupported",
  type: "ssr",
  server: "ssr.example.com",
  port: 8080,
  cipher: "aes-256-cfb",
  password: "pw",
  protocol: "origin",
  obfs: "plain",
};

test("sing-box 导出映射 ss/socks5 类型，并让需要 TLS 的协议启用 TLS", () => {
  assert.equal(proxyToSingbox(SS).type, "shadowsocks");
  assert.equal(proxyToSingbox(SOCKS5).type, "socks");
  assert.equal(proxyToSingbox(SS).method, "aes-256-gcm");

  for (const [proxy, name] of [[HY2, "hy2.example.com"], [TUIC, "tuic.example.com"], [ANYTLS, "anytls.example.com"]]) {
    const ob = proxyToSingbox(proxy);
    assert.ok(ob, `${proxy.name} should not be dropped`);
    assert.equal(ob.tls.enabled, true, `${proxy.type} must enable TLS`);
    assert.equal(ob.tls.server_name, name);
    assert.equal(ob.tls.insecure, true);
  }
  assert.deepEqual(proxyToSingbox(HY2).obfs, { type: "salamander", password: "obfs/pw" });
  assert.equal(proxyToSingbox(TUIC).congestion_control, "bbr");
  assert.deepEqual(proxyToSingbox(TUIC).tls.alpn, ["h3"]);

  const httpDefault = proxyToSingbox({ name: "h", type: "http", server: "h.example.com", port: 8080 });
  assert.equal(httpDefault.tls, undefined);
  assert.equal(proxyToSingbox(HTTP_TLS).tls.enabled, true);
  assert.equal(proxyToSingbox(HTTP_TLS).tls.insecure, true);

  const hy1 = proxyToSingbox(HY1);
  assert.equal(hy1.type, "hysteria");
  assert.equal(hy1.up_mbps, 10);
  assert.equal(hy1.down_mbps, 50);
  assert.equal(hy1.tls.enabled, true);
});

test("sing-box 导出保留 vless/vmess/trojan 的 transport 与 reality 字段", () => {
  const ws = proxyToSingbox(VLESS_WS);
  assert.deepEqual(ws.transport, { type: "ws", path: "/ws", headers: { Host: "cdn.example.com" } });
  assert.equal(ws.tls.enabled, true);
  assert.equal(ws.tls.server_name, "ws.example.com");
  assert.equal(ws.tls.insecure, true);

  const grpc = proxyToSingbox(VLESS_GRPC);
  assert.deepEqual(grpc.transport, { type: "grpc", service_name: "svc" });
  assert.equal(grpc.flow, "xtls-rprx-vision");

  const reality = proxyToSingbox(VLESS_REALITY);
  assert.equal(reality.tls.reality.enabled, true);
  assert.equal(reality.tls.reality.public_key, "Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA");
  assert.equal(reality.tls.reality.short_id, "9de0781494911ff3");
  assert.equal(reality.tls.utls.fingerprint, "chrome");

  const h2 = proxyToSingbox(VLESS_H2);
  assert.equal(h2.transport.type, "http");
  assert.equal(h2.transport.path, "/h2");
  assert.deepEqual(h2.transport.host, ["h2.example.com"]);

  const hu = proxyToSingbox(VLESS_HTTPUPGRADE);
  assert.equal(hu.transport.type, "httpupgrade");
  assert.equal(hu.transport.path, "/upgrade");
  assert.equal(hu.transport.host, "hu.example.com");
  assert.equal(hu.transport.headers, undefined);

  const vmess = proxyToSingbox(VMESS_WS);
  assert.deepEqual(vmess.transport, { type: "ws", path: "/v", headers: { Host: "v.example.com" } });
  assert.equal(vmess.security, "auto");

  const trojan = proxyToSingbox(TROJAN_WS);
  assert.deepEqual(trojan.transport, { type: "ws", path: "/t", headers: { Host: "t.example.com" } });
  assert.equal(trojan.tls.enabled, true);
  assert.equal(trojan.tls.insecure, true);
});

test("无效 reality 密钥被跳过，unsafe 指纹不会写进 sing-box 配置", () => {
  const badReality = {
    name: "bad-reality",
    type: "vless",
    server: "badr.example.com",
    port: 443,
    uuid: "88888888-8888-8888-8888-888888888888",
    tls: true,
    servername: "badr.example.com",
    "reality-opts": { "public-key": "", "short-id": "abcd" },
  };
  assert.equal(proxyToSingbox(badReality), null);

  const plainUnsafe = { name: "plain-unsafe", type: "vless", server: "u.example.com", port: 443, uuid: "u", tls: true, servername: "u.example.com", "client-fingerprint": "unsafe" };
  const plainOb = proxyToSingbox(plainUnsafe);
  assert.equal(plainOb.tls.enabled, true);
  assert.equal(plainOb.tls.utls, undefined);

  const realityUnsafe = {
    ...VLESS_REALITY,
    name: "reality-unsafe",
    "client-fingerprint": "unsafe",
  };
  const realityOb = proxyToSingbox(realityUnsafe);
  assert.equal(realityOb.tls.utls.fingerprint, "chrome");
});

test("selector 只引用实际输出的 outbound，不因不支持协议产生悬空引用", () => {
  const proxies = [SS, HY2, ANYTLS, SSR, VLESS_WS, TROJAN_WS];
  const exported = buildSingboxExport(proxies);
  const cfg = JSON.parse(exported.json);
  assert.equal(exported.skipped, 1);
  assert.equal(exported.exported, 5);

  const selector = cfg.outbounds.find((o) => o.type === "selector");
  assert.ok(selector);
  const tags = new Set(cfg.outbounds.map((o) => o.tag));
  assert.equal(selector.outbounds.length, 5);
  for (const ref of selector.outbounds) {
    assert.ok(tags.has(ref), `selector references missing tag: ${ref}`);
  }
  assert.ok(tags.has(selector.default));
  assert.ok(!tags.has(SSR.name), "unsupported SSR node should not appear in selector");

  const invalid = [SSR];
  const emptyExport = buildSingboxExport(invalid);
  assert.equal(emptyExport.exported, 0);
  const emptyCfg = JSON.parse(emptyExport.json);
  const emptySelector = emptyCfg.outbounds.find((o) => o.type === "selector");
  assert.deepEqual(emptySelector.outbounds, ["direct"]);
  assert.equal(emptySelector.default, "direct");
});

test("Base64 导出对中文/日文/波斯文/emoji 名称不抛错且可回读", () => {
  const proxies = [
    VMESS_WS,
    SS,
    ANYTLS,
    { ...HY2, name: "کانال تلگرام 🚀" },
  ];
  const stats = buildBase64WithStats(proxies);
  assert.equal(stats.count, 4);
  assert.equal(stats.skipped, 0);
  assert.ok(stats.text.length > 100);

  const decoded = decodeBase64Utf8(buildBase64(proxies));
  const lines = decoded.split("\n");
  assert.equal(lines.length, 4);
  assert.ok(lines[0].startsWith("vmess://"));
  const vmessPayload = JSON.parse(Buffer.from(lines[0].slice("vmess://".length), "base64").toString("utf8"));
  assert.equal(vmessPayload.ps, "香港🇭🇰 vmess");
  assert.ok(lines[1].startsWith("ss://"));
  assert.ok(lines[2].startsWith("anytls://"));
  assert.ok(decodeURIComponent(lines[3].split("#")[1]) === "کانال تلگرام 🚀");

  const bad = buildBase64WithStats([SSR]);
  assert.equal(bad.count, 0);
  assert.equal(bad.skipped, 1);
});

test("VLESS URI 导出保留 ws/grpc/http/httpupgrade 的 host/path/serviceName", () => {
  const wsUri = proxyToUri(VLESS_WS);
  assert.ok(wsUri.startsWith("vless://"));
  const wsUrl = new URL(wsUri);
  assert.equal(wsUrl.username, "11111111-1111-1111-1111-111111111111");
  assert.equal(wsUrl.hostname, "[2001:db8::10]");
  assert.equal(wsUrl.searchParams.get("type"), "ws");
  assert.equal(wsUrl.searchParams.get("host"), "cdn.example.com");
  assert.equal(wsUrl.searchParams.get("path"), "/ws");
  assert.equal(wsUrl.searchParams.get("sni"), "ws.example.com");
  assert.equal(wsUrl.searchParams.get("security"), "tls");

  const grpcUrl = new URL(proxyToUri(VLESS_GRPC));
  assert.equal(grpcUrl.searchParams.get("type"), "grpc");
  assert.equal(grpcUrl.searchParams.get("serviceName"), "svc");
  assert.equal(grpcUrl.searchParams.get("flow"), "xtls-rprx-vision");

  const h2Url = new URL(proxyToUri(VLESS_H2));
  assert.equal(h2Url.searchParams.get("type"), "http");
  assert.equal(h2Url.searchParams.get("path"), "/h2");
  assert.equal(h2Url.searchParams.get("host"), "h2.example.com");

  const huUrl = new URL(proxyToUri(VLESS_HTTPUPGRADE));
  assert.equal(huUrl.searchParams.get("type"), "httpupgrade");
  assert.equal(huUrl.searchParams.get("path"), "/upgrade");
  assert.equal(huUrl.searchParams.get("host"), "hu.example.com");

  const realityUrl = new URL(proxyToUri(VLESS_REALITY));
  assert.equal(realityUrl.searchParams.get("security"), "reality");
  assert.equal(realityUrl.searchParams.get("pbk"), "Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA");
  assert.equal(realityUrl.searchParams.get("sid"), "9de0781494911ff3");
  assert.equal(realityUrl.searchParams.get("fp"), "chrome");
});

test("URI 导出正确编码特殊字符与 IPv6，hysteria 不再冒充 hysteria2", () => {
  const trojan = new URL(proxyToUri(TROJAN_WS));
  assert.equal(trojan.protocol, "trojan:");
  assert.equal(trojan.hostname, "[2001:db8::10]");
  assert.equal(trojan.username, "p%2F%3C%5B%23%5D%40%3A%3F%26%3D%2B%27");
  assert.equal(decodeURIComponent(trojan.username), "p/<[#]@:?&=+'") ;
  assert.equal(trojan.searchParams.get("type"), "ws");
  assert.equal(trojan.searchParams.get("host"), "t.example.com");

  const hy2 = new URL(proxyToUri(HY2));
  assert.equal(hy2.protocol, "hysteria2:");
  assert.equal(hy2.username, "a%2Fb%3Dc%3D%3D");
  assert.equal(hy2.searchParams.get("obfs"), "salamander");
  assert.equal(hy2.searchParams.get("obfs-password"), "obfs/pw");
  assert.equal(hy2.searchParams.get("insecure"), "1");

  const hy1 = new URL(proxyToUri(HY1));
  assert.equal(hy1.protocol, "hysteria:");
  assert.equal(hy1.searchParams.get("auth"), "auth-token");
  assert.equal(hy1.searchParams.get("peer"), "hy1.example.com");
  assert.equal(hy1.searchParams.get("upmbps"), "10");
  assert.equal(hy1.searchParams.get("downmbps"), "50");

  const socks = new URL(proxyToUri(SOCKS5));
  assert.equal(socks.protocol, "socks5:");
  assert.equal(socks.hostname, "[2001:db8::20]");
  assert.equal(decodeURIComponent(socks.username), "u/name");
  assert.equal(decodeURIComponent(socks.password), "p@ss:word");

  const tuic = new URL(proxyToUri(TUIC));
  assert.equal(tuic.username, "77777777-7777-7777-7777-777777777777");
  assert.equal(tuic.password, "tuic%2Fpass");

  const ss = proxyToUri(SS);
  assert.match(ss, /^ss:\/\/[A-Za-z0-9+/=]+@ss\.example\.com:8388#/);
  const ssCred = ss.slice("ss://".length).split("@")[0];
  assert.equal(decodeBase64Utf8(ssCred), "aes-256-gcm:ss-pass");
});

test("导出的 sing-box JSON 通过真实 sing-box check", (t) => {
  const binary = findSingbox();
  if (!binary) {
    t.skip("sing-box binary not found (set SINGBOX_BIN or place ./sing-box)");
    return;
  }
  const proxies = [
    VLESS_WS, VLESS_GRPC, VLESS_REALITY, VLESS_H2, VLESS_HTTPUPGRADE,
    VMESS_WS, TROJAN_WS, SS, SOCKS5, HY2, HY1, TUIC, ANYTLS, HTTP_TLS,
    SSR,
    // 旧数据里可能出现的坏节点：前端导出也不应把它们写进配置
    { name: "bad-vmess", type: "vmess", server: "x.example.com", port: 443, uuid: "u", cipher: false, alterId: 0 },
    { name: "bad-hy2-obfs", type: "hysteria2", server: "y.example.com", port: 443, password: "pw", sni: "y.example.com", obfs: "salamander", "obfs-password": "" },
  ];
  const exported = buildSingboxExport(proxies);
  assert.ok(exported.skipped >= 2);
  assert.ok(!exported.json.includes("bad-vmess"));
  assert.ok(!exported.json.includes("bad-hy2-obfs"));

  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "sb-frontend-"));
  const file = path.join(dir, "config.json");
  fs.writeFileSync(file, exported.json, "utf8");
  const res = spawnSync(binary, ["check", "-c", file], { encoding: "utf8" });
  fs.rmSync(dir, { recursive: true, force: true });
  assert.equal(res.status, 0, res.stdout + res.stderr);
});

test("buildSingboxJson 返回可解析 JSON", () => {
  const text = buildSingboxJson([SS, VLESS_WS]);
  const cfg = JSON.parse(text);
  assert.equal(cfg.route.final, "🚀 节点选择");
  assert.ok(cfg.outbounds.some((o) => o.type === "selector"));
});

test("SS AEAD-2022 按 SIP002 导出百分号编码 userinfo，其他方法保持 Base64URL", () => {
  const key = Buffer.from("A".repeat(16)).toString("base64"); // ends with ==
  const p2022 = {
    name: "ss2022",
    type: "ss",
    server: "ss22.example.com",
    port: 8388,
    cipher: "2022-blake3-aes-128-gcm",
    password: key,
  };
  const uri = proxyToUri(p2022);
  assert.ok(uri.startsWith("ss://2022-blake3-aes-128-gcm:"), uri);
  const userinfo = uri.slice("ss://".length).split("@")[0];
  const [method, encPwd] = userinfo.split(":");
  assert.equal(method, "2022-blake3-aes-128-gcm");
  assert.ok(!encPwd.includes("="));
  assert.equal(decodeURIComponent(encPwd), key);

  const multi = proxyToUri({ ...p2022, password: `${key}:${key}` });
  const [, multiPwd] = multi.slice("ss://".length).split("@")[0].split(":");
  assert.equal(decodeURIComponent(multiPwd), `${key}:${key}`);

  const plainUri = proxyToUri(SS);
  assert.ok(!plainUri.includes("aes-256-gcm:"), plainUri);
});

test("VMess URI 仅在 insecure 为真时写入 allowInsecure", () => {
  const insecure = { ...VMESS_WS, "skip-cert-verify": true };
  const payload = JSON.parse(Buffer.from(proxyToUri(insecure).slice("vmess://".length), "base64").toString("utf8"));
  assert.equal(payload.allowInsecure, true);
  for (const value of [undefined, false, "0", "false"]) {
    const p = { ...VMESS_WS, "skip-cert-verify": value };
    const obj = JSON.parse(Buffer.from(proxyToUri(p).slice("vmess://".length), "base64").toString("utf8"));
    assert.equal(obj.allowInsecure, undefined, `value=${value}`);
  }
});

test("浏览器导出的 skip-cert-verify 严格布尔解析不把字符串 false 当作开启", () => {
  const variants = [
    { ...VLESS_WS, "skip-cert-verify": "false" },
    { ...VLESS_WS, "skip-cert-verify": "0" },
    { ...TROJAN_WS, "skip-cert-verify": "false" },
    { ...HY2, "skip-cert-verify": "0" },
    { ...HTTP_TLS, "skip-cert-verify": "false" },
  ];
  for (const p of variants) {
    const ob = proxyToSingbox(p);
    assert.ok(!(ob.tls && ob.tls.insecure), `${p.type} should not be insecure`);
    const uri = proxyToUri(p);
    assert.ok(uri && !uri.includes("allowInsecure=1") && !uri.includes("insecure=1"), uri);
  }
  for (const value of [true, "true", "1", "yes", "on"]) {
    const ob = proxyToSingbox({ ...VLESS_WS, "skip-cert-verify": value });
    assert.equal(ob.tls.insecure, true, `value=${value}`);
  }
});

test("HTTP Upgrade 导出写入 transport.host 而不是 headers.Host", () => {
  const explicit = {
    name: "hu",
    type: "vless",
    server: "hu.example.com",
    port: 443,
    uuid: "11111111-1111-1111-1111-111111111111",
    tls: true,
    servername: "tls.example.com",
    network: "httpupgrade",
    "ws-opts": { path: "/up", headers: { Host: "cdn.example.com" } },
  };
  const viaFlag = {
    ...explicit,
    name: "hu-flag",
    network: "ws",
    "ws-opts": { path: "/up", headers: { Host: "cdn.example.com" }, "v2ray-http-upgrade": true },
  };
  for (const p of [explicit, viaFlag]) {
    const ob = proxyToSingbox(p);
    assert.equal(ob.transport.type, "httpupgrade");
    assert.equal(ob.transport.host, "cdn.example.com");
    assert.equal(ob.transport.headers, undefined);
  }
});

test("Clash http-opts 与 h2-opts 分开处理，http-opts 无法表达时显式跳过", () => {
  const http11 = {
    name: "vhttp",
    type: "vless",
    server: "example.com",
    port: 443,
    uuid: "11111111-1111-1111-1111-111111111111",
    tls: true,
    servername: "example.com",
    network: "http",
    "http-opts": { method: "GET", path: ["/custom"], headers: { Host: ["a.example.com"] } },
  };
  assert.equal(proxyToUri(http11), null);
  assert.equal(proxyToSingbox(http11), null);
  const exported = buildSingboxExport([http11]);
  assert.equal(exported.exported, 0);
  assert.equal(exported.skipped, 1);

  const h2 = {
    ...VLESS_H2,
    "h2-opts": { path: "/h2", host: ["a.example.com", "b.example.com"] },
  };
  const ob = proxyToSingbox(h2);
  assert.equal(ob.transport.type, "http");
  assert.deepEqual(ob.transport.host, ["a.example.com", "b.example.com"]);
  const h2Url = new URL(proxyToUri(h2));
  assert.equal(h2Url.searchParams.get("type"), "http");
  assert.equal(h2Url.searchParams.get("host"), "a.example.com,b.example.com");
});

test("index.html 零可导出节点阻止空导出并使用实际导出数", () => {
  const index = fs.readFileSync(path.join(ROOT, "docs", "index.html"), "utf8");
  assert.ok(!index.includes("buildBase64(filtered)"));
  assert.ok(index.includes("st.count === 0"));
  assert.ok(index.includes("subnet-${st.count}.txt"));
  const guards = index.match(/if \(!st\) return;/g) || [];
  assert.ok(guards.length >= 3);
  const skipMsgs = index.match(/st\.skipped/g) || [];
  assert.ok(skipMsgs.length >= 3);
});

test("VMess httpupgrade 导出使用 httpupgrade 网络并保留 host/path", () => {
  const viaFlag = {
    name: "vmess-hu-flag",
    type: "vmess",
    server: "v.example.com",
    port: 443,
    uuid: "66666666-6666-6666-6666-666666666666",
    alterId: 0,
    cipher: "auto",
    tls: true,
    servername: "v.example.com",
    network: "ws",
    "ws-opts": { path: "/up", headers: { Host: "cdn.example.com" }, "v2ray-http-upgrade": true },
  };
  const viaNetwork = { ...viaFlag, name: "vmess-hu-net", network: "httpupgrade" };
  for (const p of [viaFlag, viaNetwork]) {
    const uri = proxyToUri(p);
    assert.ok(uri && uri.startsWith("vmess://"), String(uri));
    const obj = JSON.parse(decodeBase64Utf8(uri.slice("vmess://".length)));
    assert.equal(obj.net, "httpupgrade", p.name);
    assert.equal(obj.host, "cdn.example.com", p.name);
    assert.equal(obj.path, "/up", p.name);
  }
});

test("index.html btnSingbox/btnClash 在可导出节点为 0 时阻止下载并提示跳过", () => {
  const index = fs.readFileSync(path.join(ROOT, "docs", "index.html"), "utf8");
  assert.ok(index.includes("exported.exported === 0"));
  assert.ok(index.includes("没有可导出的节点"));
  const clashStart = index.indexOf('$("btnClash").onclick');
  const clashEnd = index.indexOf('$("btnBase64").onclick');
  assert.ok(clashStart >= 0 && clashEnd > clashStart);
  const clashHandler = index.slice(clashStart, clashEnd);
  assert.ok(!clashHandler.includes("if (!filtered.length) return;"));
  assert.ok(clashHandler.includes("没有可导出的节点") || clashHandler.includes("showNoExportable"));
  const singboxStart = index.indexOf('$("btnSingbox").onclick');
  assert.ok(singboxStart >= 0);
  const singboxHandler = index.slice(singboxStart);
  assert.ok(singboxHandler.includes("exported.exported === 0"));
  assert.ok(singboxHandler.includes("没有可导出的节点") || singboxHandler.includes("showNoExportable"));
});

test("index.html 使用本地 vendor js-yaml，不再依赖 esm.sh", async () => {
  const index = fs.readFileSync(path.join(ROOT, "docs", "index.html"), "utf8");
  assert.ok(index.includes("./vendor/js-yaml.mjs"));
  assert.ok(!index.includes("esm.sh"));
  const mod = await import("../docs/vendor/js-yaml.mjs");
  assert.deepEqual(mod.default.load("a: 1\nb: [x, y]\n"), { a: 1, b: ["x", "y"] });
});

test("旧版 all.yaml 的 skip-cert-verify 不传播到导出，带显式标记的新版才保留", () => {
  const legacyProxy = { ...VLESS_WS, name: "legacy" };
  const legacyDoc = { proxies: [legacyProxy] };
  const legacy = clashDocumentProxies(legacyDoc);
  assert.equal(legacy.length, 1);
  assert.equal("skip-cert-verify" in legacy[0], false);
  assert.equal("skip-cert-verify" in legacyProxy, true, "不能修改输入对象");
  const legacyOb = proxyToSingbox(legacy[0]);
  assert.ok(!(legacyOb.tls && legacyOb.tls.insecure));
  assert.ok(!proxyToUri(legacy[0]).includes("allowInsecure=1"));

  const trusted = clashDocumentProxies({ "x-insecure-explicit": true, proxies: [legacyProxy] });
  assert.equal(trusted[0]["skip-cert-verify"], true);
  assert.equal(proxyToSingbox(trusted[0]).tls.insecure, true);
  assert.ok(proxyToUri(trusted[0]).includes("allowInsecure=1"));

  for (const marker of [undefined, false, "true", 1]) {
    const doc = marker === undefined ? { proxies: [legacyProxy] } : { "x-insecure-explicit": marker, proxies: [legacyProxy] };
    assert.equal("skip-cert-verify" in clashDocumentProxies(doc)[0], false, `marker=${marker}`);
  }
});

test("index.html 通过 clashDocumentProxies 清洗旧版 skip-cert-verify", () => {
  const index = fs.readFileSync(path.join(ROOT, "docs", "index.html"), "utf8");
  assert.ok(index.includes("clashDocumentProxies"));
  assert.ok(!index.includes("Array.isArray(doc.proxies) ? doc.proxies.filter"));
});

function loadIndexRegionHelpers() {
  const index = fs.readFileSync(path.join(ROOT, "docs", "index.html"), "utf8");
  const flagBlock = (index.match(/const FLAG_TO_CC = \{[\s\S]*?\};/) || [""])[0];
  const ccLine = (index.match(/const CC_REGEX = .*;/) || [""])[0];
  const fnMatch = index.match(/function extractRegion\(proxy\) \{[\s\S]*?\n\}/);
  assert.ok(ccLine && fnMatch, "index.html 缺少地区识别函数");
  const factory = new Function(`${flagBlock}\n${ccLine}\n${fnMatch[0]}\nreturn extractRegion;`);
  return factory();
}

test("index.html extractRegion 识别任意国旗并保留未知地区兜底", () => {
  const extractRegion = loadIndexRegionHelpers();
  assert.equal(extractRegion({ name: "🇦🇹 Austria 01" }), "AT");
  assert.equal(extractRegion({ name: "🇺🇸 US node" }), "US");
  assert.equal(extractRegion({ name: "HK-01" }), "HK");
  assert.equal(extractRegion({ name: "hysteria2-2171505926" }), "?");
});

function loadClassifySource() {
  const html = fs.readFileSync(path.join(ROOT, "docs", "sources.html"), "utf8");
  const m = html.match(/function classifySource\(s\) \{[\s\S]*?\n\}/);
  assert.ok(m, "sources.html 缺少 classifySource");
  return new Function(`${m[0]}\nreturn classifySource;`)();
}

test("sources.html classifySource 把 HTTP 200 但 0 节点归为非健康", () => {
  const classifySource = loadClassifySource();
  assert.equal(classifySource({ ok: true, nodes: 0, consecutive_dead: 9 }), "dead");
  assert.equal(classifySource({ ok: true, nodes: 0, consecutive_dead: 0 }), "dying");
  assert.equal(classifySource({ ok: true, nodes: 5, consecutive_dead: 0 }), "ok");
  assert.equal(classifySource({ ok: false, nodes: 0, consecutive_dead: 3 }), "dead");
});
