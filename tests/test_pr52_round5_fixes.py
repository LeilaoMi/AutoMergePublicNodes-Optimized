"""PR #52 第五轮 CodeRabbit 意见回归测试（先红后绿）。"""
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
from typing import Any

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.generator import regenerate_output_from_yaml, write_outputs
from core.parser import Node

ROOT = Path(__file__).resolve().parents[1]
UUID = "11111111-1111-1111-1111-111111111111"


def _find_bin(env_name: str, name: str) -> str | None:
    explicit = os.environ.get(env_name)
    candidates = [explicit] if explicit else []
    candidates += [str(ROOT / name), str(ROOT / f"bin/{name}"), shutil.which(name)]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    return None


def _vless_node(tag: str = "v") -> Node:
    return Node("vless", tag, "v.example", 443, {
        "uuid": UUID,
        "tls": {"enabled": True, "server_name": "v.example"},
    })


class I4SingboxDefaultDnsTests(unittest.TestCase):
    """I4：sing-box DNS 默认解析回到经代理的 dns-proxy，而不是无条件直连。"""

    def _generated_config(self) -> dict[str, Any]:
        with tempfile.TemporaryDirectory() as d:
            write_outputs([_vless_node()], d, prefix="all", repo_path="o/r")
            return json.loads((Path(d) / "all.json").read_text(encoding="utf-8"))

    def test_dns_defaults_to_proxy_and_has_no_unconditional_direct_rule(self) -> None:
        cfg = self._generated_config()
        dns = cfg["dns"]
        self.assertIn("dns-proxy", [server.get("tag") for server in dns["servers"]])
        self.assertEqual(dns.get("final"), "dns-proxy")
        for rule in dns.get("rules", []):
            conditions = set(rule) - {"action", "server"}
            self.assertTrue(conditions, f"无条件 DNS 规则会遮蔽 final: {rule}")
        self.assertEqual(cfg["route"]["default_domain_resolver"], {"server": "dns-direct"})

    def test_singbox_check_and_startup_smoke_pass(self) -> None:
        from tools.validate_outputs import _smoke_run_singbox

        binary = _find_bin("SINGBOX_BIN", "sing-box")
        if not binary:
            self.skipTest("sing-box binary not found")
        with tempfile.TemporaryDirectory() as d:
            write_outputs([_vless_node()], d, prefix="all", repo_path="o/r")
            json_path = str(Path(d) / "all.json")
            check = subprocess.run([binary, "check", "-c", json_path],
                                   capture_output=True, text=True)
            self.assertEqual(check.returncode, 0, check.stdout + check.stderr)
            ok, detail = _smoke_run_singbox(binary, json_path, timeout=4.0)
            self.assertTrue(ok, detail)


class I2ExplicitInsecureWithoutUrlMatchTests(unittest.TestCase):
    """I2：带显式标记的 YAML 没有匹配 .urls 记录时保留自身 insecure。"""

    PROXY: dict[str, Any] = {
        "name": "vless-tls",
        "type": "vless",
        "server": "v.example.com",
        "port": 443,
        "uuid": UUID,
        "tls": True,
        "servername": "v.example.com",
        "skip-cert-verify": True,
    }

    def _regenerate(self, doc: dict[str, Any], urls: str) -> Path:
        work = Path(tempfile.mkdtemp(prefix="pr52-r5-"))
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        (work / "verified.yaml").write_text(
            yaml.dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")
        (work / "verified.urls").write_text(urls, encoding="utf-8")
        regenerate_output_from_yaml(str(work / "verified.yaml"), str(work), "verified", repo_path="o/r")
        return work

    def _outbound_insecure(self, work: Path) -> bool:
        cfg = json.loads((work / "verified.json").read_text(encoding="utf-8"))
        outbound = next(o for o in cfg["outbounds"] if o.get("tag") == "vless-tls")
        return bool(outbound["tls"]["insecure"])

    def test_marked_document_keeps_insecure_when_no_url_matches(self) -> None:
        work = self._regenerate({"x-insecure-explicit": True, "proxies": [self.PROXY]}, "")
        doc = yaml.safe_load((work / "verified.yaml").read_text(encoding="utf-8"))
        self.assertIs(doc["proxies"][0].get("skip-cert-verify"), True)
        self.assertIs(self._outbound_insecure(work), True)

    def test_legacy_document_without_url_match_still_clears_insecure(self) -> None:
        work = self._regenerate({"proxies": [self.PROXY]}, "")
        doc = yaml.safe_load((work / "verified.yaml").read_text(encoding="utf-8"))
        self.assertNotIn("skip-cert-verify", doc["proxies"][0])
        self.assertIs(self._outbound_insecure(work), False)

    def test_marked_document_with_url_match_still_takes_url_value(self) -> None:
        url = f"vless://{UUID}@v.example.com:443?security=tls&sni=v.example.com#vless-tls\n"
        work = self._regenerate({"x-insecure-explicit": True, "proxies": [self.PROXY]}, url)
        doc = yaml.safe_load((work / "verified.yaml").read_text(encoding="utf-8"))
        self.assertNotIn("skip-cert-verify", doc["proxies"][0])
        self.assertIs(self._outbound_insecure(work), False)


class I5HealthReportDuplicateTagsTests(unittest.TestCase):
    """I5：重复 tag 检查重新覆盖 urltest 等分组。"""

    def test_urltest_group_tag_collision_is_reported(self) -> None:
        from tools.health_report import build_health_report

        url = "vless://x@a.example:443#dup\n"
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            (out / "verified.json").write_text(json.dumps({
                "outbounds": [
                    {"type": "selector", "tag": "proxy", "outbounds": ["♻️ Auto"]},
                    {"type": "urltest", "tag": "♻️ Auto", "outbounds": ["dup"]},
                    {"type": "vless", "tag": "dup", "server": "a.example", "server_port": 443},
                    {"type": "vless", "tag": "♻️ Auto", "server": "b.example", "server_port": 443},
                    {"type": "direct", "tag": "direct"},
                ],
            }), encoding="utf-8")
            (out / "verified.yaml").write_text(
                "proxies:\n- name: dup\n  type: vless\n  server: a.example\n  port: 443\n"
                "- name: ♻️ Auto\n  type: vless\n  server: b.example\n  port: 443\n",
                encoding="utf-8")
            (out / "verified.urls").write_text(url, encoding="utf-8")
            (out / "verified.txt").write_text(
                base64.b64encode(url.encode()).decode(), encoding="utf-8")
            (out / "verified.converter.md").write_text("# x\n", encoding="utf-8")
            report = build_health_report(str(out), "verified")

        prefix = report["prefixes"]["verified"]
        self.assertEqual(prefix["duplicate_json_tags"], ["♻️ Auto"])
        self.assertFalse(prefix["ok"])
        self.assertEqual(prefix["json_node_count"], 2)


if __name__ == "__main__":
    unittest.main()
