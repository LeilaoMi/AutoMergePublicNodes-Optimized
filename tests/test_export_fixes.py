"""回归测试：sing-box/Clash 导出合法性、解析边界、URL 无损回读与 skip-cert-verify 默认值。"""
from __future__ import annotations

import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.generator import node_to_clash, node_to_url, write_outputs
from core.parser import Node, parse_clash_proxy, parse_content

ROOT = Path(__file__).resolve().parents[1]


def _find_client_bin(env_name: str, name: str) -> str | None:
    explicit = os.environ.get(env_name)
    candidates = [explicit] if explicit else []
    candidates += [str(ROOT / name), str(ROOT / f"bin/{name}"), shutil.which(name)]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    return None


def _run_singbox_check(config_path: str) -> tuple[int, str]:
    binary = _find_client_bin("SINGBOX_BIN", "sing-box")
    if not binary:
        raise unittest.SkipTest("sing-box binary not found (set SINGBOX_BIN or place ./sing-box)")
    proc = subprocess.run([binary, "check", "-c", config_path], capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def _run_mihomo_check(config_path: str, home_dir: str) -> tuple[int, str]:
    binary = _find_client_bin("MIHOMO_BIN", "mihomo")
    if not binary:
        raise unittest.SkipTest("mihomo binary not found (set MIHOMO_BIN or place ./mihomo)")
    proc = subprocess.run([binary, "-t", "-f", config_path, "-d", home_dir], capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


VALID_MIXED_YAML = """
proxies:
  - name: vless-ws
    type: vless
    server: 2001:db8::10
    port: 443
    uuid: 11111111-1111-1111-1111-111111111111
    tls: true
    servername: ws.example.com
    skip-cert-verify: true
    network: ws
    ws-opts:
      path: /ws
      headers:
        Host: cdn.example.com
  - name: vless-reality
    type: vless
    server: reality.example.com
    port: 443
    uuid: 22222222-2222-2222-2222-222222222222
    flow: xtls-rprx-vision
    tls: true
    servername: www.apple.com
    reality-opts:
      public-key: Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA
      short-id: 9de0781494911ff3
    client-fingerprint: chrome
  - name: vless-h2
    type: vless
    server: h2.example.com
    port: 443
    uuid: 33333333-3333-3333-3333-333333333333
    tls: true
    servername: h2.example.com
    network: h2
    h2-opts:
      path: /h2
      host:
        - h2.example.com
  - name: vmess-grpc
    type: vmess
    server: vmess.example.com
    port: 443
    uuid: 44444444-4444-4444-4444-444444444444
    alterId: 0
    cipher: auto
    tls: true
    servername: vmess.example.com
    network: grpc
    grpc-opts:
      grpc-service-name: svc
  - name: trojan-ws
    type: trojan
    server: trojan.example.com
    port: 443
    password: trojan-pass
    sni: trojan.example.com
    skip-cert-verify: true
    network: ws
    ws-opts:
      path: /t
  - name: ss-aes
    type: ss
    server: ss.example.com
    port: 8388
    cipher: aes-256-gcm
    password: ss-pass
  - name: ss-2022
    type: ss
    server: ss2022.example.com
    port: 443
    cipher: 2022-blake3-aes-256-gcm
    password: AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=:BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB=
  - name: hy2
    type: hysteria2
    server: hy2.example.com
    port: 443
    password: hy2-pass
    sni: hy2.example.com
    skip-cert-verify: true
    obfs: salamander
    obfs-password: obfs-pass
  - name: hy1
    type: hysteria
    server: hy1.example.com
    port: 443
    auth-str: hy1-auth
    up: 10 Mbps
    down: 50 Mbps
    sni: hy1.example.com
  - name: tuic1
    type: tuic
    server: tuic.example.com
    port: 443
    uuid: 55555555-5555-5555-5555-555555555555
    password: tuic-pass
    sni: tuic.example.com
    congestion-controller: bbr
    alpn:
      - h3
    skip-cert-verify: true
  - name: anytls1
    type: anytls
    server: anytls.example.com
    port: 443
    password: anytls-pass
    sni: anytls.example.com
  - name: http1
    type: http
    server: http.example.com
    port: 8080
  - name: socks1
    type: socks5
    server: socks.example.com
    port: 1080
  - name: ssr1
    type: ssr
    server: ssr.example.com
    port: 8080
    cipher: aes-256-cfb
    password: ssr-pass
    protocol: origin
    obfs: plain
"""


class SingboxConfigGenerationTests(unittest.TestCase):
    def test_generated_singbox_config_is_valid_for_1_14(self):
        nodes = parse_content(VALID_MIXED_YAML)
        self.assertEqual(len(nodes), 14)
        with tempfile.TemporaryDirectory() as d:
            write_outputs(nodes, d, prefix="mixed", repo_path="o/r")
            cfg_path = str(Path(d) / "mixed.json")
            cfg = json.loads(Path(cfg_path).read_text(encoding="utf-8"))

            outbounds = cfg["outbounds"]
            types = [ob["type"] for ob in outbounds]
            self.assertNotIn("url-test", types)
            self.assertIn("urltest", types)
            for ob in outbounds:
                if ob["type"] == "urltest":
                    self.assertIsInstance(ob["interval"], str)
                    self.assertTrue(ob["interval"].endswith("s"))
            # DNS 使用 1.12+ 新格式，不含旧式 address / outbound 规则
            for server in cfg["dns"]["servers"]:
                self.assertIn("type", server)
                self.assertNotIn("address", server)
            self.assertNotIn("outbound", json.dumps(cfg["dns"].get("rules", [])))
            self.assertIn("default_domain_resolver", cfg["route"])
            # sing-box 不支持 SSR：不应输出非法 outbound，selector 不能引用不存在的 tag
            self.assertNotIn("shadowsocksr", types)
            tags = {ob["tag"] for ob in outbounds}
            for ob in outbounds:
                refs = []
                if ob["type"] == "selector":
                    refs = ob.get("outbounds", [])
                elif ob["type"] == "urltest":
                    refs = ob.get("outbounds", [])
                for ref in refs:
                    self.assertIn(ref, tags, f"{ob['tag']} references missing {ref}")
            for ob in outbounds:
                if ob["type"] == "vless":
                    tls = ob.get("tls") or {}
                    if tls.get("reality"):
                        self.assertTrue((tls.get("utls") or {}).get("fingerprint"))

            rc, out = _run_singbox_check(cfg_path)
            self.assertEqual(rc, 0, out)

    def test_health_report_generated_outputs_ignore_urltest_groups(self):
        from tools.health_report import build_health_report

        nodes = parse_content(VALID_MIXED_YAML)
        with tempfile.TemporaryDirectory() as d:
            write_outputs(nodes, d, prefix="verified", repo_path="o/r")
            (Path(d) / "stats.json").write_text("{}", encoding="utf-8")
            report = build_health_report(d, "verified")
        self.assertEqual(report["prefixes"]["verified"]["json_node_count"], len(nodes) - 1)


class ParserBoundaryValidationTests(unittest.TestCase):
    PROXIES_YAML = """
proxies:
  - {name: good-vmess, type: vmess, server: a.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, alterId: 0, cipher: auto}
  - {name: bad-vmess-bool, type: vmess, server: b.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, alterId: 0, cipher: false}
  - {name: bad-vmess-http, type: vmess, server: c.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, alterId: 0, cipher: http}
  - {name: bad-vmess-empty, type: vmess, server: d.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, alterId: 0, cipher: ""}
  - {name: bad-flow-direct, type: vless, server: e.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, tls: true, servername: e.example, flow: xtls-rprx-direct}
  - {name: good-flow-udp443, type: vless, server: f.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, tls: true, servername: f.example, flow: xtls-rprx-vision-udp443}
  - {name: bad-ss-method, type: ss, server: g.example, port: 8388, cipher: "\\ufffd\\ufffd", password: p}
  - {name: bad-ss-chacha20-poly1305, type: ss, server: h.example, port: 8388, cipher: chacha20-poly1305, password: p}
  - {name: bad-ss-chacha20, type: ss, server: i.example, port: 8388, cipher: chacha20, password: p}
  - {name: bad-ss-2022-key, type: ss, server: j.example, port: 443, cipher: 2022-blake3-aes-256-gcm, password: not-a-valid-key}
  - {name: good-ss-2022, type: ss, server: k.example, port: 443, cipher: 2022-blake3-aes-256-gcm, password: "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=:BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB="}
  - {name: bad-hy2-obfs, type: hysteria2, server: l.example, port: 443, password: p, sni: l.example, obfs: salamander, obfs-password: ""}
  - {name: good-hy2-obfs, type: hysteria2, server: m.example, port: 443, password: p, sni: m.example, obfs: salamander, obfs-password: x}
  - {name: bad-reality-pbk, type: vless, server: n.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, tls: true, servername: n.example, reality-opts: {public-key: "", short-id: abcd}}
  - {name: bad-reality-sid, type: vless, server: o.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, tls: true, servername: o.example, reality-opts: {public-key: Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA, short-id: "123"}}
  - {name: bad-vless-flow, type: vless, server: p.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, tls: true, servername: p.example, flow: xtls-rprx-direct}
"""
    EXPECTED = [
        "good-vmess", "good-flow-udp443", "good-ss-2022", "good-hy2-obfs",
    ]

    def test_parse_content_filters_invalid_nodes_at_boundary(self):
        nodes = parse_content(self.PROXIES_YAML)
        self.assertEqual([n.tag for n in nodes], self.EXPECTED)
        flow_node = next(n for n in nodes if n.tag == "good-flow-udp443")
        self.assertEqual(flow_node.raw.get("flow"), "xtls-rprx-vision")

    def test_parse_url_filters_invalid_and_normalizes_flow(self):
        urls = "\n".join([
            "vless://11111111-1111-1111-1111-111111111111@a.example:443?security=tls&flow=xtls-rprx-direct#bad-flow",
            "vless://11111111-1111-1111-1111-111111111111@b.example:443?security=tls&flow=xtls-rprx-vision-udp443#vision-udp443",
            "ss://" + base64.b64encode(b"garbage-method:pw").decode() + "@c.example:8388#bad-ss",
            "hysteria2://pw@d.example:443?obfs=salamander#bad-hy2",
            "hysteria2://pw@e.example:443?obfs=salamander&obfs-password=ok#good-hy2",
        ])
        nodes = parse_content(urls)
        self.assertEqual([n.tag for n in nodes], ["vision-udp443", "good-hy2"])
        self.assertEqual(nodes[0].raw.get("flow"), "xtls-rprx-vision")

    def test_vless_reality_keeps_utls_fingerprint(self):
        yaml_text = """
proxies:
  - name: reality-no-fp
    type: vless
    server: r.example
    port: 443
    uuid: 11111111-1111-1111-1111-111111111111
    tls: true
    servername: www.apple.com
    reality-opts:
      public-key: Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA
      short-id: 9de0781494911ff3
  - name: reality-fp
    type: vless
    server: r2.example
    port: 443
    uuid: 11111111-1111-1111-1111-111111111111
    tls: true
    servername: www.apple.com
    client-fingerprint: firefox
    reality-opts:
      public-key: Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA
      short-id: 9de0781494911ff3
"""
        nodes = parse_content(yaml_text)
        self.assertEqual(len(nodes), 2)
        fp0 = (nodes[0].raw["tls"].get("utls") or {}).get("fingerprint")
        fp1 = (nodes[1].raw["tls"].get("utls") or {}).get("fingerprint")
        self.assertEqual(fp0, "chrome")
        self.assertEqual(fp1, "firefox")

    def test_unsafe_utls_fingerprint_is_normalized_for_singbox(self):
        yaml_text = """
proxies:
  - {name: plain-unsafe, type: vless, server: u.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, tls: true, servername: u.example, client-fingerprint: unsafe}
  - {name: reality-unsafe, type: vless, server: r.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, tls: true, servername: r.example, client-fingerprint: unsafe, reality-opts: {public-key: Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA, short-id: abcd}}
"""
        nodes = parse_content(yaml_text)
        self.assertEqual(len(nodes), 2)
        self.assertNotIn("utls", nodes[0].raw["tls"])
        self.assertEqual(nodes[1].raw["tls"]["utls"]["fingerprint"], "chrome")

    def test_yaml_dumper_quotes_leading_zero_short_id(self):
        yaml_text = """
proxies:
  - {name: zero-sid, type: vless, server: z.example, port: 443, uuid: 11111111-1111-1111-1111-111111111111, tls: true, servername: z.example, reality-opts: {public-key: Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA, short-id: "09"}}
"""
        nodes = parse_content(yaml_text)
        self.assertEqual(len(nodes), 1)
        with tempfile.TemporaryDirectory() as d:
            write_outputs(nodes, d, prefix="z", repo_path="o/r")
            dumped = (Path(d) / "z.yaml").read_text(encoding="utf-8")
        self.assertIn("short-id: '09'", dumped)
        self.assertEqual(yaml.safe_load(dumped)["proxies"][0]["reality-opts"]["short-id"], "09")

    def test_parse_clash_proxy_h2_transport_is_preserved(self):
        node = parse_clash_proxy({
            "name": "h2", "type": "vless", "server": "h.example", "port": 443,
            "uuid": "11111111-1111-1111-1111-111111111111", "tls": True,
            "servername": "h.example", "network": "h2",
            "h2-opts": {"path": "/h2", "host": ["h.example"]},
        })
        assert node is not None
        transport = (node.raw or {}).get("transport") or {}
        self.assertEqual(transport.get("type"), "http")
        self.assertEqual(transport.get("path"), "/h2")
        self.assertEqual(transport.get("host"), ["h.example"])


class SkipCertVerifyDefaultTests(unittest.TestCase):
    def test_parse_clash_defaults_skip_cert_verify_to_false(self):
        node = parse_clash_proxy({
            "name": "trojan-default", "type": "trojan", "server": "t.example", "port": 443,
            "password": "pw", "sni": "t.example",
        })
        assert node is not None
        self.assertFalse(node.raw["tls"]["insecure"])

        node_true = parse_clash_proxy({
            "name": "trojan-true", "type": "trojan", "server": "t.example", "port": 443,
            "password": "pw", "sni": "t.example", "skip-cert-verify": True,
        })
        assert node_true is not None
        self.assertTrue(node_true.raw["tls"]["insecure"])

        node_false = parse_clash_proxy({
            "name": "trojan-false", "type": "trojan", "server": "t.example", "port": 443,
            "password": "pw", "sni": "t.example", "skip-cert-verify": False,
        })
        assert node_false is not None
        self.assertFalse(node_false.raw["tls"]["insecure"])

    def test_generated_clash_yaml_does_not_force_skip_cert_verify_true(self):
        nodes = parse_content(VALID_MIXED_YAML)
        with tempfile.TemporaryDirectory() as d:
            write_outputs(nodes, d, prefix="mixed", repo_path="o/r")
            clash = yaml.safe_load((Path(d) / "mixed.yaml").read_text(encoding="utf-8"))
        by_name = {p["name"]: p for p in clash["proxies"]}
        self.assertNotIn("skip-cert-verify", by_name["vless-h2"])
        self.assertFalse(by_name["vless-h2"].get("skip-cert-verify", False))
        self.assertTrue(by_name["vless-ws"].get("skip-cert-verify", False))
        self.assertTrue(by_name["hy2"].get("skip-cert-verify", False))

        plain = node_to_clash(parse_content("trojan://pw@t.example:443?sni=t.example#t")[0])
        assert plain is not None
        self.assertFalse(plain.get("skip-cert-verify", False))

    def test_url_parsers_only_set_insecure_when_requested(self):
        trojan = parse_content("trojan://pw@t.example:443?sni=t.example#t")[0]
        self.assertFalse(trojan.raw["tls"]["insecure"])
        trojan_insecure = parse_content("trojan://pw@t.example:443?sni=t.example&allowInsecure=1#t")[0]
        self.assertTrue(trojan_insecure.raw["tls"]["insecure"])
        hy2_default = parse_content("hysteria2://pw@h.example:443?sni=h.example#h")[0]
        self.assertFalse(hy2_default.raw["tls"]["insecure"])
        hy2_insecure = parse_content("hysteria2://pw@h.example:443?sni=h.example&insecure=1#h")[0]
        self.assertTrue(hy2_insecure.raw["tls"]["insecure"])


class UrlExportTests(unittest.TestCase):
    def _roundtrip(self, node: Node) -> Node:
        url = node_to_url(node)
        self.assertTrue(url, f"empty URL for {node.type}")
        parsed = parse_content(url)
        self.assertEqual(len(parsed), 1, f"roundtrip failed for {node.type}: {url}")
        return parsed[0]

    def test_ipv6_authority_uses_brackets_and_roundtrips(self):
        cases = [
            Node("vless", "v6-vless", "2001:db8::1", 443, {"uuid": "11111111-1111-1111-1111-111111111111"}),
            Node("trojan", "v6-trojan", "2001:db8::2", 443, {"password": "pw", "tls": {"enabled": True, "server_name": "t.example"}}),
            Node("shadowsocks", "v6-ss", "2001:db8::3", 8388, {"method": "aes-128-gcm", "password": "pw"}),
            Node("hysteria2", "v6-hy2", "2001:db8::4", 443, {"password": "pw", "tls": {"enabled": True, "server_name": "h.example"}}),
            Node("tuic", "v6-tuic", "2001:db8::5", 443, {"uuid": "55555555-5555-5555-5555-555555555555", "password": "pw", "tls": {"enabled": True, "server_name": "u.example", "alpn": ["h3"]}}),
            Node("anytls", "v6-anytls", "2001:db8::6", 443, {"password": "pw", "tls": {"enabled": True, "server_name": "a.example"}}),
            Node("socks", "v6-socks", "2001:db8::7", 1080, {}),
            Node("http", "v6-http", "2001:db8::8", 8080, {}),
            Node("shadowsocksr", "v6-ssr", "2001:db8::9", 8080, {"method": "aes-256-cfb", "password": "pw", "protocol": "origin", "obfs": "plain"}),
        ]
        for node in cases:
            with self.subTest(node=node.tag):
                url = node_to_url(node)
                if node.type != "shadowsocksr":
                    self.assertIn(f"[{node.server}]:{node.server_port}", url)
                parsed = self._roundtrip(node)
                self.assertEqual(parsed.server, node.server)
                self.assertEqual(parsed.server_port, node.server_port)

    def test_special_characters_in_credentials_roundtrip(self):
        special = "p/<[#]@%:?&=+"
        cases = [
            Node("trojan", "t-special", "t.example", 443, {"password": special, "tls": {"enabled": True, "server_name": "t.example"}}),
            Node("hysteria2", "h-special", "h.example", 443, {"password": special, "tls": {"enabled": True, "server_name": "h.example"}}),
            Node("anytls", "a-special", "a.example", 443, {"password": special, "tls": {"enabled": True, "server_name": "a.example"}}),
            Node("tuic", "u-special", "u.example", 443, {"uuid": "55555555-5555-5555-5555-555555555555", "password": special, "tls": {"enabled": True, "server_name": "u.example", "alpn": ["h3"]}}),
            Node("socks", "s-special", "s.example", 1080, {"username": "user/name", "password": special}),
            Node("http", "h-special", "ht.example", 8080, {"username": "user/name", "password": special}),
        ]
        for node in cases:
            with self.subTest(node=node.tag):
                parsed = self._roundtrip(node)
                self.assertEqual(parsed.raw.get("password"), special)
                if node.type in ("socks", "http"):
                    self.assertEqual(parsed.raw.get("username"), "user/name")

    def test_vless_transport_query_roundtrip(self):
        node = Node("vless", "v-ws", "v.example", 443, {
            "uuid": "11111111-1111-1111-1111-111111111111",
            "tls": {"enabled": True, "server_name": "v.example"},
            "transport": {"type": "ws", "path": "/a b?x=1", "headers": {"Host": "cdn.example"}},
        })
        parsed = self._roundtrip(node)
        self.assertEqual(parsed.raw["transport"]["type"], "ws")
        self.assertEqual(parsed.raw["transport"]["path"], "/a b?x=1")
        self.assertEqual(parsed.raw["transport"]["headers"]["Host"], "cdn.example")

    def test_real_data_sized_batch_all_urls_roundtrip(self):
        nodes = parse_content(VALID_MIXED_YAML)
        with tempfile.TemporaryDirectory() as d:
            count = write_outputs(nodes, d, prefix="mixed", repo_path="o/r")
            urls_text = (Path(d) / "mixed.urls").read_text(encoding="utf-8")
        lines = [line for line in urls_text.splitlines() if line.strip()]
        self.assertEqual(count, len(nodes))
        self.assertEqual(len(lines), len(nodes))
        for line in lines:
            self.assertEqual(len(parse_content(line)), 1, line)


class ClashYamlClientValidationTests(unittest.TestCase):
    def test_generated_clash_yaml_passes_mihomo(self):
        nodes = parse_content(VALID_MIXED_YAML)
        with tempfile.TemporaryDirectory() as d:
            write_outputs(nodes, d, prefix="mixed", repo_path="o/r")
            yaml_path = str(Path(d) / "mixed.yaml")
            home = str(Path(d) / "mihomo-home")
            os.makedirs(home, exist_ok=True)
            rc, out = _run_mihomo_check(yaml_path, home)
        self.assertEqual(rc, 0, out)


if __name__ == "__main__":
    unittest.main()
