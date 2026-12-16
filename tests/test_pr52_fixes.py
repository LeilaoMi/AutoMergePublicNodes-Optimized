"""PR #52 审核意见修复的回归测试（先红后绿）。"""
from __future__ import annotations

import base64
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.generator import node_to_clash, node_to_singbox, node_to_url, write_outputs
from core.parser import Node, is_valid_node, parse_clash_proxy, parse_content, parse_url

ROOT = Path(__file__).resolve().parents[1]
UUID = "11111111-1111-1111-1111-111111111111"
KEY16 = base64.b64encode(b"A" * 16).decode()
KEY32 = base64.b64encode(b"B" * 32).decode()


def _find_bin(env_name: str, name: str) -> str | None:
    explicit = os.environ.get(env_name)
    candidates = [explicit] if explicit else []
    candidates += [str(ROOT / name), str(ROOT / f"bin/{name}"), shutil.which(name)]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    return None


def _vless_node(tag: str = "v", **raw_extra) -> Node:
    raw = {"uuid": UUID, "tls": {"enabled": True, "server_name": "v.example"}}
    raw.update(raw_extra)
    return Node("vless", tag, "v.example", 443, raw)


class C1SingboxStartupTests(unittest.TestCase):
    def test_dns_direct_has_no_detour_and_smoke_run_passes(self):
        from tools.validate_outputs import _smoke_run_singbox

        with tempfile.TemporaryDirectory() as d:
            write_outputs([_vless_node()], d, prefix="all", repo_path="o/r")
            json_path = str(Path(d) / "all.json")
            cfg = json.loads(Path(json_path).read_text(encoding="utf-8"))
            servers = {s["tag"]: s for s in cfg["dns"]["servers"]}
            self.assertNotIn("detour", servers["dns-direct"])
            self.assertTrue(any(ob["type"] == "direct" for ob in cfg["outbounds"]))

            binary = _find_bin("SINGBOX_BIN", "sing-box")
            if not binary:
                self.skipTest("sing-box binary not found")
            ok, detail = _smoke_run_singbox(binary, json_path, timeout=4.0)
            self.assertTrue(ok, detail)

            broken = copy.deepcopy(cfg)
            for server in broken["dns"]["servers"]:
                if server["tag"] == "dns-direct":
                    server["detour"] = "direct"
            broken_path = str(Path(d) / "broken.json")
            Path(broken_path).write_text(json.dumps(broken), encoding="utf-8")
            ok_broken, _ = _smoke_run_singbox(binary, broken_path, timeout=4.0)
            self.assertFalse(ok_broken)


class M1PreservedOutputTests(unittest.TestCase):
    YAML_TEXT = (
        "proxies:\n"
        "  - name: keep-vless\n"
        "    type: vless\n"
        "    server: keep.example.com\n"
        "    port: 443\n"
        f"    uuid: {UUID}\n"
        "    tls: true\n"
        "    servername: keep.example.com\n"
        "  - name: keep-trojan\n"
        "    type: trojan\n"
        "    server: keep2.example.com\n"
        "    port: 443\n"
        "    password: pw\n"
        "    sni: keep2.example.com\n"
    )

    def test_regenerate_output_from_yaml_rebuilds_current_format(self):
        from core.generator import regenerate_output_from_yaml

        with tempfile.TemporaryDirectory() as d:
            Path(d, "verified.yaml").write_text(self.YAML_TEXT, encoding="utf-8")
            Path(d, "verified.json").write_text(
                json.dumps({"outbounds": [{"type": "url-test", "tag": "old"}],
                            "dns": {"servers": [{"address": "https://223.5.5.5/dns-query", "tag": "dns-direct"}]}}),
                encoding="utf-8",
            )
            Path(d, "verified.urls").write_text("hysteria2://broken-line\n", encoding="utf-8")
            count = regenerate_output_from_yaml(str(Path(d) / "verified.yaml"), d, "verified", repo_path="o/r")
            self.assertEqual(count, 2)
            cfg = json.loads(Path(d, "verified.json").read_text(encoding="utf-8"))
            self.assertNotIn('"url-test"', json.dumps(cfg))
            self.assertIn('"urltest"', json.dumps(cfg))
            for server in cfg["dns"]["servers"]:
                self.assertIn("type", server)
                self.assertNotIn("address", server)
            urls = [line for line in Path(d, "verified.urls").read_text(encoding="utf-8").splitlines() if line.strip()]
            self.assertEqual(len(urls), 2)
            for line in urls:
                self.assertEqual(len(parse_content(line)), 1, line)

            binary = _find_bin("SINGBOX_BIN", "sing-box")
            if binary:
                proc = subprocess.run([binary, "check", "-c", str(Path(d) / "verified.json")],
                                      capture_output=True, text=True)
                self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_cli_regenerates_only_preserved_prefixes(self):
        from tools.regenerate_preserved_outputs import regenerate_preserved

        with tempfile.TemporaryDirectory() as d:
            for prefix in ("verified", "global"):
                Path(d, f"{prefix}.yaml").write_text(self.YAML_TEXT, encoding="utf-8")
                Path(d, f"{prefix}.json").write_text('{"legacy": true}', encoding="utf-8")
            Path(d, "stats.json").write_text(
                json.dumps({"output_guard": {"verified": {"preserved": True},
                                              "global": {"preserved": False}}}),
                encoding="utf-8",
            )
            result = regenerate_preserved(d, repo_path="o/r", branch="main")
            self.assertIn("verified", result)
            self.assertNotIn("global", result)
            self.assertNotEqual(Path(d, "verified.json").read_text(encoding="utf-8"), '{"legacy": true}')
            self.assertEqual(Path(d, "global.json").read_text(encoding="utf-8"), '{"legacy": true}')


class M2Ss2022UriTests(unittest.TestCase):
    def test_ss2022_uri_uses_sip002_percent_encoding(self):
        node = Node("shadowsocks", "ss22", "example.com", 8388,
                    {"method": "2022-blake3-aes-128-gcm", "password": KEY16})
        url = node_to_url(node)
        self.assertTrue(url.startswith("ss://2022-blake3-aes-128-gcm:"), url)
        userinfo = url[len("ss://"):].split("@", 1)[0]
        method, password = userinfo.split(":", 1)
        self.assertEqual(method, "2022-blake3-aes-128-gcm")
        self.assertNotIn("=", password)
        self.assertEqual(unquote(password), KEY16)
        parsed = parse_content(url)
        self.assertEqual(len(parsed), 1, url)
        self.assertEqual(parsed[0].raw["method"], "2022-blake3-aes-128-gcm")
        self.assertEqual(parsed[0].raw["password"], KEY16)

    def test_ss_non2022_keeps_base64url_userinfo(self):
        node = Node("shadowsocks", "ss", "example.com", 8388,
                    {"method": "aes-128-gcm", "password": "pw"})
        url = node_to_url(node)
        userinfo = url[len("ss://"):].split("@", 1)[0]
        self.assertNotIn(":", userinfo)
        self.assertEqual(base64.urlsafe_b64decode(userinfo + "=" * ((4 - len(userinfo) % 4) % 4)).decode(),
                         "aes-128-gcm:pw")

    def test_parse_sip002_plaintext_userinfo_unquotes_both_parts(self):
        url = f"ss://2022-blake3-aes-128-gcm:{quote(KEY16, safe='')}@example.com:8388#x"
        node = parse_url(url)
        assert node is not None
        self.assertEqual(node.raw["method"], "2022-blake3-aes-128-gcm")
        self.assertEqual(node.raw["password"], KEY16)

        whole = quote(f"2022-blake3-aes-128-gcm:{KEY16}", safe="")
        node2 = parse_url(f"ss://{whole}@example.com:8388#x")
        assert node2 is not None
        self.assertEqual(node2.raw["method"], "2022-blake3-aes-128-gcm")
        self.assertEqual(node2.raw["password"], KEY16)

    def test_multiuser_2022_password_roundtrip(self):
        password = f"{KEY16}:{KEY16}"
        node = Node("shadowsocks", "ss22-multi", "example.com", 8388,
                    {"method": "2022-blake3-aes-128-gcm", "password": password})
        parsed = parse_content(node_to_url(node))
        self.assertEqual(len(parsed), 1)
        self.assertEqual(parsed[0].raw["password"], password)


class M3VmessInsecureTests(unittest.TestCase):
    def _vmess(self, insecure: bool | None) -> Node:
        tls = {"enabled": True, "server_name": "sni.example.com"}
        if insecure is not None:
            tls["insecure"] = insecure
        return Node("vmess", "vm", "example.com", 443, {
            "uuid": UUID, "security": "auto", "alter_id": 0, "tls": tls,
        })

    def test_vmess_uri_writes_allow_insecure_only_when_true(self):
        url = node_to_url(self._vmess(True))
        payload = json.loads(base64.b64decode(url[len("vmess://"):]).decode())
        self.assertIs(payload.get("allowInsecure"), True)
        back = parse_url(url)
        assert back is not None
        self.assertTrue(back.raw["tls"]["insecure"])

        for insecure in (False, None):
            url2 = node_to_url(self._vmess(insecure))
            payload2 = json.loads(base64.b64decode(url2[len("vmess://"):]).decode())
            self.assertNotIn("allowInsecure", payload2)
            back2 = parse_url(url2)
            assert back2 is not None
            self.assertFalse(back2.raw["tls"]["insecure"])


class M4StrictBoolTests(unittest.TestCase):
    def test_vmess_allow_insecure_string_values(self):
        for value, expected in (("0", False), ("false", False), ("1", True), ("true", True), ("yes", True)):
            payload = {"v": "2", "ps": "x", "add": "example.com", "port": 443, "id": UUID,
                       "aid": "0", "scy": "auto", "net": "tcp", "tls": "tls", "sni": "x",
                       "allowInsecure": value}
            url = "vmess://" + base64.b64encode(json.dumps(payload).encode()).decode()
            node = parse_url(url)
            assert node is not None
            self.assertIs(node.raw["tls"]["insecure"], expected, value)

    def test_clash_skip_cert_verify_string_values_all_protocols(self):
        base = {"name": "x", "server": "example.com", "port": 443, "skip-cert-verify": "false"}
        proxies = [
            {**base, "type": "vless", "uuid": UUID, "tls": True, "servername": "example.com"},
            {**base, "type": "vmess", "uuid": UUID, "cipher": "auto", "tls": True, "servername": "example.com"},
            {**base, "type": "trojan", "password": "pw", "sni": "example.com"},
            {**base, "type": "hysteria2", "password": "pw", "sni": "example.com"},
            {**base, "type": "hysteria", "auth-str": "auth", "sni": "example.com"},
            {**base, "type": "tuic", "uuid": UUID, "password": "pw", "sni": "example.com"},
            {**base, "type": "anytls", "password": "pw", "sni": "example.com"},
            {**base, "type": "http", "tls": True},
        ]
        for proxy in proxies:
            with self.subTest(type=proxy["type"]):
                node = parse_clash_proxy(proxy)
                assert node is not None
                self.assertIs(node.raw["tls"]["insecure"], False)
                true_proxy = {**proxy, "skip-cert-verify": "true"}
                node_true = parse_clash_proxy(true_proxy)
                assert node_true is not None
                self.assertIs(node_true.raw["tls"]["insecure"], True)
                zero_proxy = {**proxy, "skip-cert-verify": "0"}
                node_zero = parse_clash_proxy(zero_proxy)
                assert node_zero is not None
                self.assertIs(node_zero.raw["tls"]["insecure"], False)


class M5Hysteria2ObfsTests(unittest.TestCase):
    def test_url_rejects_unknown_obfs_and_accepts_salamander(self):
        self.assertIsNone(parse_url(
            "hysteria2://pass@example.com:443?sni=example.com&obfs=unknown&obfs-password=x#bad"))
        good = parse_url("hysteria2://pass@example.com:443?sni=example.com&obfs=salamander&obfs-password=x#ok")
        assert good is not None
        self.assertEqual(good.raw["obfs"]["type"], "salamander")
        plain = parse_url("hysteria2://pass@example.com:443?sni=example.com#plain")
        assert plain is not None
        self.assertNotIn("obfs", plain.raw)

    def test_clash_rejects_unknown_obfs_and_requires_tls(self):
        bad = parse_clash_proxy({"name": "bad", "type": "hysteria2", "server": "example.com", "port": 443,
                                 "password": "pw", "sni": "example.com", "obfs": "unknown", "obfs-password": "x"})
        self.assertIsNone(bad)
        good = parse_clash_proxy({"name": "good", "type": "hysteria2", "server": "example.com", "port": 443,
                                  "password": "pw", "sni": "example.com", "obfs": "salamander", "obfs-password": "x"})
        assert good is not None
        no_tls = Node("hysteria2", "no-tls", "example.com", 443, {
            "password": "pw", "obfs": {"type": "salamander", "password": "x"}, "tls": {"enabled": False},
        })
        self.assertFalse(is_valid_node(no_tls))


class M6HttpUpgradeHostTests(unittest.TestCase):
    def test_url_parser_and_generator_use_transport_host(self):
        url = (f"vless://{UUID}@example.com:443?security=tls&sni=tls.example.com"
               "&type=httpupgrade&host=cdn.example.com&path=%2Fup#v")
        node = parse_url(url)
        assert node is not None
        tp = node.raw["transport"]
        self.assertEqual(tp["type"], "httpupgrade")
        self.assertEqual(tp["path"], "/up")
        self.assertEqual(tp.get("host"), "cdn.example.com")
        ob = node_to_singbox(node)
        assert ob is not None
        self.assertEqual(ob["transport"].get("host"), "cdn.example.com")

        exported = node_to_url(node)
        q = parse_qs(urlparse(exported).query)
        self.assertEqual(q.get("host"), ["cdn.example.com"])
        back = parse_url(exported)
        assert back is not None
        self.assertEqual(back.raw["transport"].get("host"), "cdn.example.com")

        trojan = parse_url("trojan://pw@example.com:443?sni=tls.example.com"
                           "&type=httpupgrade&host=cdn.example.com&path=%2Fup#t")
        assert trojan is not None
        self.assertEqual(trojan.raw["transport"].get("host"), "cdn.example.com")

    def test_legacy_headers_host_is_still_readable(self):
        node = Node("vless", "legacy", "example.com", 443, {
            "uuid": UUID, "tls": {"enabled": True, "server_name": "tls.example.com"},
            "transport": {"type": "httpupgrade", "path": "/up", "headers": {"Host": "cdn.example.com"}},
        })
        q = parse_qs(urlparse(node_to_url(node)).query)
        self.assertEqual(q.get("host"), ["cdn.example.com"])
        ob = node_to_singbox(node)
        assert ob is not None
        self.assertEqual(ob["transport"].get("host"), "cdn.example.com")


class M7FingerprintTypeTests(unittest.TestCase):
    def test_non_string_fingerprint_does_not_drop_yaml(self):
        text = f"""
proxies:
  - name: bad
    type: vless
    server: a.example.com
    port: 443
    uuid: {UUID}
    tls: true
    servername: a.example.com
    client-fingerprint: [chrome]
  - name: reality-bad
    type: vless
    server: b.example.com
    port: 443
    uuid: {UUID}
    tls: true
    servername: b.example.com
    client-fingerprint: [chrome]
    reality-opts: {{public-key: Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA, short-id: abcd}}
  - name: good
    type: trojan
    server: c.example.com
    port: 443
    password: pw
"""
        nodes = parse_content(text)
        self.assertEqual(sorted(n.tag for n in nodes), ["bad", "good", "reality-bad"])
        by_tag = {n.tag: n for n in nodes}
        self.assertNotIn("utls", by_tag["bad"].raw["tls"])
        self.assertEqual(by_tag["reality-bad"].raw["tls"]["utls"]["fingerprint"], "chrome")


class M8HttpOptsVsH2Tests(unittest.TestCase):
    def test_http_opts_and_h2_opts_are_separated(self):
        http_node = parse_clash_proxy({
            "name": "vhttp", "type": "vless", "server": "example.com", "port": 443,
            "uuid": UUID, "tls": True, "servername": "example.com",
            "network": "http",
            "http-opts": {"method": "GET", "path": ["/custom"], "host": ["a.example.com"],
                          "headers": {"X-Test": "1"}},
        })
        assert http_node is not None
        tp = http_node.raw["transport"]
        self.assertEqual(tp["type"], "http")
        self.assertEqual(tp["path"], "/custom")
        self.assertEqual(tp["host"], ["a.example.com"])
        self.assertEqual(tp.get("method"), "GET")
        self.assertEqual(tp.get("headers", {}).get("X-Test"), "1")
        clash = node_to_clash(http_node)
        assert clash is not None
        self.assertEqual(clash.get("network"), "http")
        self.assertNotIn("h2-opts", clash)
        http_opts = clash.get("http-opts") or {}
        self.assertEqual((http_opts.get("path") or [None])[0], "/custom")
        self.assertEqual(http_opts.get("method"), "GET")
        self.assertEqual(node_to_url(http_node), "")
        self.assertIsNone(node_to_singbox(http_node))

        h2_node = parse_clash_proxy({
            "name": "vh2", "type": "vless", "server": "example.com", "port": 443,
            "uuid": UUID, "tls": True, "servername": "example.com",
            "network": "h2", "h2-opts": {"path": "/h2", "host": ["h.example.com"]},
        })
        assert h2_node is not None
        h2_tp = h2_node.raw["transport"]
        self.assertEqual(h2_tp["type"], "h2")
        self.assertEqual(h2_tp["path"], "/h2")
        self.assertEqual(h2_tp["host"], ["h.example.com"])
        h2_clash = node_to_clash(h2_node)
        assert h2_clash is not None
        self.assertEqual(h2_clash.get("network"), "h2")
        self.assertEqual(h2_clash.get("h2-opts"),
                         {"path": "/h2", "host": ["h.example.com"]})
        h2_url = node_to_url(h2_node)
        q = parse_qs(urlparse(h2_url).query)
        self.assertEqual(q.get("type"), ["http"])
        self.assertEqual(q.get("host"), ["h.example.com"])
        self.assertEqual(parse_content(h2_url)[0].raw["transport"]["type"], "h2")

        vmess_http = parse_clash_proxy({
            "name": "vm-http", "type": "vmess", "server": "example.com", "port": 443,
            "uuid": UUID, "cipher": "auto", "tls": True, "servername": "example.com",
            "network": "http", "http-opts": {"path": ["/vm"], "host": ["vm.example.com"]},
        })
        assert vmess_http is not None
        self.assertEqual(vmess_http.raw["transport"]["path"], "/vm")
        self.assertEqual(vmess_http.raw["transport"]["type"], "http")

    def test_http_opts_nodes_pass_mihomo(self):
        binary = _find_bin("MIHOMO_BIN", "mihomo")
        if not binary:
            self.skipTest("mihomo binary not found")
        node = parse_clash_proxy({
            "name": "vhttp", "type": "vless", "server": "example.com", "port": 443,
            "uuid": UUID, "tls": True, "servername": "example.com",
            "network": "http",
            "http-opts": {"method": "GET", "path": ["/custom"], "host": ["a.example.com"],
                          "headers": {"Host": ["a.example.com"]}},
        })
        assert node is not None
        with tempfile.TemporaryDirectory() as d:
            write_outputs([node], d, prefix="http", repo_path="o/r")
            home = Path(d) / "home"
            home.mkdir()
            proc = subprocess.run([binary, "-t", "-f", str(Path(d) / "http.yaml"), "-d", str(home)],
                                  capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


class M9ClashHttpUpgradeTests(unittest.TestCase):
    def test_node_to_clash_maps_httpupgrade_for_vless_trojan_vmess(self):
        nodes = [
            Node("vless", "vless-hu", "example.com", 443, {
                "uuid": UUID, "tls": {"enabled": True, "server_name": "tls.example.com"},
                "transport": {"type": "httpupgrade", "path": "/up", "host": "cdn.example.com"},
            }),
            Node("trojan", "trojan-hu", "example.com", 443, {
                "password": "pw", "tls": {"enabled": True, "server_name": "tls.example.com"},
                "transport": {"type": "httpupgrade", "path": "/up", "host": "cdn.example.com"},
            }),
            Node("vmess", "vmess-hu", "example.com", 443, {
                "uuid": UUID, "security": "auto", "alter_id": 0,
                "tls": {"enabled": True, "server_name": "tls.example.com"},
                "transport": {"type": "httpupgrade", "path": "/up", "host": "cdn.example.com"},
            }),
        ]
        for node in nodes:
            with self.subTest(type=node.type):
                proxy = node_to_clash(node)
                assert proxy is not None
                self.assertEqual(proxy.get("network"), "ws")
                ws = proxy.get("ws-opts") or {}
                self.assertIs(ws.get("v2ray-http-upgrade"), True)
                self.assertEqual(ws.get("path"), "/up")
                self.assertEqual((ws.get("headers") or {}).get("Host"), "cdn.example.com")
                back = parse_clash_proxy(proxy)
                assert back is not None
                self.assertEqual(back.raw["transport"]["type"], "httpupgrade")
                self.assertEqual(back.raw["transport"].get("host"), "cdn.example.com")

        binary = _find_bin("MIHOMO_BIN", "mihomo")
        if binary:
            with tempfile.TemporaryDirectory() as d:
                write_outputs(nodes, d, prefix="hu", repo_path="o/r")
                home = Path(d) / "home"
                home.mkdir()
                proc = subprocess.run([binary, "-t", "-f", str(Path(d) / "hu.yaml"), "-d", str(home)],
                                      capture_output=True, text=True)
                self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


class m1MultiHostRoundtripTests(unittest.TestCase):
    def test_multi_http_host_roundtrips(self):
        for node in (
            Node("vless", "multi", "example.com", 443, {
                "uuid": UUID, "tls": {"enabled": True, "server_name": "example.com"},
                "transport": {"type": "h2", "path": "/p", "host": ["a.example.com", "b.example.com"]},
            }),
            Node("trojan", "multi-t", "example.com", 443, {
                "password": "pw", "tls": {"enabled": True, "server_name": "example.com"},
                "transport": {"type": "h2", "path": "/p", "host": ["a.example.com", "b.example.com"]},
            }),
            Node("vmess", "multi-vm", "example.com", 443, {
                "uuid": UUID, "security": "auto", "alter_id": 0,
                "tls": {"enabled": True, "server_name": "example.com"},
                "transport": {"type": "h2", "path": "/p", "host": ["a.example.com", "b.example.com"]},
            }),
        ):
            with self.subTest(type=node.type):
                url = node_to_url(node)
                q = parse_qs(urlparse(url).query) if node.type != "vmess" else None
                if node.type == "vmess":
                    payload = json.loads(base64.b64decode(url[len("vmess://"):]).decode())
                    self.assertEqual(payload.get("host"), "a.example.com,b.example.com")
                else:
                    assert q is not None
                    self.assertEqual(q.get("host"), ["a.example.com,b.example.com"])
                back = parse_content(url)
                self.assertEqual(len(back), 1, url)
                self.assertEqual(back[0].raw["transport"]["host"], ["a.example.com", "b.example.com"])


class m2SsrPlusEncodingTests(unittest.TestCase):
    def test_ssr_query_plus_is_percent_encoded(self):
        tag = "x¾"
        self.assertIn("+", base64.b64encode(tag.encode()).decode())
        node = Node("shadowsocksr", tag, "example.com", 8388, {
            "method": "aes-128-cfb", "password": "pw", "protocol": "origin", "obfs": "plain",
            "obfs_param": tag, "protocol_param": tag,
        })
        url = node_to_url(node)
        back = parse_url(url)
        assert back is not None
        self.assertEqual(back.tag, tag)
        self.assertEqual(back.raw.get("obfs_param"), tag)
        self.assertEqual(back.raw.get("protocol_param"), tag)


class m3ToSingboxCopyTests(unittest.TestCase):
    def test_node_to_singbox_does_not_mutate_raw_tls(self):
        raw = {
            "uuid": UUID,
            "tls": {"enabled": True, "server_name": "sni.example.com",
                    "reality": {"enabled": True, "public_key": base64.b64encode(b"B" * 32).decode(),
                                "short_id": "aa"}},
        }
        snapshot = copy.deepcopy(raw)
        node = Node("vless", "reality", "example.com", 443, raw)
        before = node_to_url(node)
        ob = node_to_singbox(node)
        assert ob is not None
        self.assertEqual(raw, snapshot)
        self.assertEqual(ob["tls"]["utls"]["fingerprint"], "chrome")
        self.assertNotIn("fp=", before)
        self.assertEqual(node_to_url(node), before)


class m4PortParsingTests(unittest.TestCase):
    def test_rejects_bool_and_non_integer_float_ports(self):
        for bad_port in (True, False, 443.5):
            with self.subTest(port=bad_port):
                payload = {"v": "2", "ps": "x", "add": "example.com", "port": bad_port,
                           "id": UUID, "aid": "0", "scy": "auto", "net": "tcp"}
                url = "vmess://" + base64.b64encode(json.dumps(payload).encode()).decode()
                self.assertIsNone(parse_url(url))
                self.assertIsNone(parse_clash_proxy({
                    "name": "x", "type": "vmess", "server": "example.com", "port": bad_port,
                    "uuid": UUID, "cipher": "auto",
                }))
        parsed = parse_url("vmess://" + base64.b64encode(json.dumps({
            "v": "2", "ps": "x", "add": "example.com", "port": "443", "id": UUID,
            "aid": "0", "scy": "auto", "net": "tcp",
        }).encode()).decode())
        assert parsed is not None
        self.assertEqual(parsed.server_port, 443)
        node = parse_clash_proxy({"name": "x", "type": "vmess", "server": "example.com",
                                  "port": "443", "uuid": UUID, "cipher": "auto"})
        assert node is not None
        self.assertEqual(node.server_port, 443)


class m6ValidateOutputsFieldCompareTests(unittest.TestCase):
    def test_compare_node_fields_detects_loss(self):
        from tools.validate_outputs import _compare_node_fields

        expected = Node("vmess", "a", "example.com", 443, {
            "uuid": UUID, "security": "auto", "alter_id": 0,
            "tls": {"enabled": True, "server_name": "example.com", "insecure": True},
        })
        same = copy.deepcopy(expected)
        self.assertEqual(_compare_node_fields(expected, same), [])
        lost_insecure = copy.deepcopy(expected)
        lost_insecure.raw["tls"]["insecure"] = False
        self.assertTrue(_compare_node_fields(expected, lost_insecure))

        multi = Node("vless", "m", "example.com", 443, {
            "uuid": UUID, "tls": {"enabled": True, "server_name": "example.com"},
            "transport": {"type": "h2", "path": "/p", "host": ["a.example.com", "b.example.com"]},
        })
        single = copy.deepcopy(multi)
        single.raw["transport"]["host"] = ["a.example.com, b.example.com"]
        self.assertTrue(_compare_node_fields(multi, single))

    def test_validate_prefix_checks_expected_fields(self):
        from tools.validate_outputs import validate_prefix

        sb = _find_bin("SINGBOX_BIN", "sing-box")
        mh = _find_bin("MIHOMO_BIN", "mihomo")
        if not sb or not mh:
            self.skipTest("client binaries not found")
        node = Node("vmess", "a", "example.com", 443, {
            "uuid": UUID, "security": "auto", "alter_id": 0,
            "tls": {"enabled": True, "server_name": "example.com", "insecure": True},
        })
        with tempfile.TemporaryDirectory() as d:
            write_outputs([node], d, prefix="p", repo_path="o/r")
            home = str(Path(d) / "home")
            os.makedirs(home, exist_ok=True)
            errors = validate_prefix(Path(d), "p", sb, mh, home, expected_nodes=[node])
            self.assertEqual(errors, [])
            changed = copy.deepcopy(node)
            changed.raw["tls"]["insecure"] = False
            errors2 = validate_prefix(Path(d), "p", sb, mh, home, expected_nodes=[changed])
            self.assertTrue(errors2)


class SonarZizmorConfigTests(unittest.TestCase):
    def test_workflow_and_regex_fixes(self):
        ci = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        update = (ROOT / ".github/workflows/update.yml").read_text(encoding="utf-8")
        self.assertIn("actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1", ci)
        self.assertIn("actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1", update)
        self.assertNotIn("# v4", ci)
        self.assertGreaterEqual(ci.count('--only-binary=":all:"'), 2)
        self.assertIn("--require-hashes", ci)
        self.assertIn("--require-hashes", update)
        self.assertIn("regenerate_preserved_outputs.py", update)
        req = (ROOT / "requirements.txt").read_text(encoding="utf-8")
        self.assertIn("--hash=sha256:", req)
        for line in req.splitlines():
            line = line.strip()
            if line and not line.startswith("#") and not line.startswith("--hash="):
                self.assertIn("==", line)
        self.assertIn('--only-binary=":all:"', req.splitlines()[1])
        exporter = (ROOT / "docs/exporter.js").read_text(encoding="utf-8")
        self.assertIn("/={1,2}$/", exporter)
        self.assertNotIn("/=+$/", exporter)
        index = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        self.assertNotIn("buildBase64(filtered)", index)
        self.assertIn("st.count === 0", index)


if __name__ == "__main__":
    unittest.main()
