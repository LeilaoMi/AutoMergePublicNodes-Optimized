"""PR #52 第二轮评审与剩余收尾项回归测试（先红后绿）。"""
from __future__ import annotations

import asyncio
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
from typing import Any, cast
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.generator import node_to_singbox, regenerate_output_from_yaml, write_chunked_outputs
from core.parser import Node, parse_clash_proxy, parse_content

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


class CR21UnicodeSsrfTests(unittest.TestCase):
    def test_validate_fetch_url_blocks_unicode_normalized_private_hosts(self):
        from core.fetcher import validate_fetch_url

        blocked = [
            "http://127。0。0。1:8080/secret",
            "http://169。254。169。254/latest/meta-data/",
            "http://127．0．0．1/x",
            "http://127｡0｡0｡1/x",
            "http://127․0․0․1/x",
            "http://１２７.０.０.１/x",
            "http://例子.com/x",
        ]
        for url in blocked:
            with self.subTest(url=url):
                self.assertIsNotNone(validate_fetch_url(url))
        for url in ("https://example.com/sub", "http://8.8.8.8/x", "https://xn--fsqu00a.com/x"):
            with self.subTest(url=url):
                self.assertIsNone(validate_fetch_url(url))

    def test_redirect_rejects_fullwidth_dot_private_target(self):
        from core.fetcher import resolve_redirect_target

        for location in ("http://127。0。0。1:8080/secret",
                         "http://169。254。169。254/latest/meta-data/"):
            with self.subTest(location=location):
                target, err = resolve_redirect_target("https://example.com/a", location)
                self.assertIsNone(target)
                self.assertIsNotNone(err)
                self.assertIn("blocked-redirect", err or "")

    def test_fetch_one_first_hop_blocks_fullwidth_private_host_before_request(self):
        from core.fetcher import _fetch_one

        class ExplodingSession:
            def __init__(self):
                self.requested: list[str] = []

            def get(self, url, **kwargs):
                self.requested.append(url)
                raise AssertionError("blocked url must not reach the HTTP client")

        session = ExplodingSession()
        ok, content, size = asyncio.run(
            _fetch_one(cast(Any, session), "http://127。0。0。1:8080/secret", timeout=1, retries=0))
        self.assertFalse(ok)
        self.assertIn("blocked", content.lower())
        self.assertEqual(size, 0)
        self.assertEqual(session.requested, [])

    def test_list_source_skips_fullwidth_private_sub_urls(self):
        from core.fetcher import Source, fetch_source

        seen: list[str] = []

        async def fake_fetch_one(session, url, timeout=15, retries=2):
            seen.append(url)
            if url == "https://list.example/sub":
                return True, (
                    "http://127。0。0。1:8080/private\n"
                    "http://169。254。169。254/latest/meta-data/\n"
                    "https://good.example/sub\n"
                ), 120
            if url == "https://good.example/sub":
                return True, f"vless://{UUID}@good.example:443?security=tls&sni=good.example#good\n", 80
            raise AssertionError(f"unexpected fetch: {url}")

        src = Source(url="https://list.example/sub", name="list", kind="list")
        with patch("core.fetcher._fetch_one", fake_fetch_one):
            result = asyncio.run(fetch_source(cast(Any, object()), src))
        self.assertTrue(result.success, result.error)
        self.assertEqual([n.tag for n in result.nodes], ["good"])
        self.assertEqual(seen, ["https://list.example/sub", "https://good.example/sub"])


class CR22TesterSingboxConversionTests(unittest.TestCase):
    @staticmethod
    def _h2_node() -> Node:
        return Node("vless", "h2-node", "h2.example.com", 443, {
            "uuid": UUID,
            "tls": {"enabled": True, "server_name": "h2.example.com"},
            "transport": {"type": "h2", "path": "/h2", "host": ["h2.example.com"]},
        })

    def test_tester_config_converts_h2_to_singbox_http_transport(self):
        from core.tester import build_singbox_config

        cfg = build_singbox_config(self._h2_node(), 11080)
        assert cfg is not None
        outbound = cfg["outbounds"][0]
        self.assertEqual(outbound["transport"], {"type": "http", "path": "/h2", "host": ["h2.example.com"]})
        self.assertEqual(outbound, node_to_singbox(self._h2_node()))

        binary = _find_bin("SINGBOX_BIN", "sing-box")
        if not binary:
            self.skipTest("sing-box binary not found")
        with tempfile.TemporaryDirectory() as d:
            cfg_path = Path(d) / "config.json"
            cfg_path.write_text(json.dumps(cfg), encoding="utf-8")
            proc = subprocess.run([binary, "check", "-c", str(cfg_path)], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_tester_skips_http_opts_like_generator_instead_of_passing_to_singbox(self):
        from core.tester import SingBoxTester, build_singbox_config

        node = parse_clash_proxy({
            "name": "vhttp", "type": "vless", "server": "example.com", "port": 443,
            "uuid": UUID, "tls": True, "servername": "example.com",
            "network": "http",
            "http-opts": {"method": "GET", "path": ["/custom"], "host": ["a.example.com"]},
        })
        assert node is not None
        self.assertIsNone(build_singbox_config(node, 11080))
        tester = SingBoxTester(sb_path=sys.executable)
        result = asyncio.run(tester.test_one(node))
        self.assertFalse(result.success)
        self.assertIn("unsupported-transport", result.error)


class CR24ChunkCleanupTests(unittest.TestCase):
    def test_write_chunked_outputs_clears_old_chunks_when_urls_empty(self):
        with tempfile.TemporaryDirectory() as d:
            nodes = [Node("vless", f"n{i}", f"n{i}.example.com", 443, {"uuid": UUID}) for i in range(2)]
            self.assertEqual(write_chunked_outputs(nodes, d, prefix="verified", chunk_size=1), 2)
            chunk_dir = Path(d) / "chunks"
            self.assertEqual(sorted(p.name for p in chunk_dir.glob("verified_*.txt")),
                             ["verified_1.txt", "verified_2.txt"])
            self.assertEqual(write_chunked_outputs([], d, prefix="verified"), 0)
            self.assertEqual(list(chunk_dir.glob("verified_*.txt")), [])

    def test_write_chunked_outputs_clears_old_chunks_when_no_url_exportable(self):
        http_opts = parse_clash_proxy({
            "name": "vhttp", "type": "vless", "server": "example.com", "port": 443,
            "uuid": UUID, "tls": True, "servername": "example.com",
            "network": "http",
            "http-opts": {"method": "GET", "path": ["/custom"], "host": ["a.example.com"]},
        })
        assert http_opts is not None
        with tempfile.TemporaryDirectory() as d:
            good = Node("vless", "good", "good.example.com", 443, {"uuid": UUID})
            self.assertEqual(write_chunked_outputs([good], d, prefix="verified"), 1)
            self.assertTrue(list((Path(d) / "chunks").glob("verified_*.txt")))
            self.assertEqual(write_chunked_outputs([http_opts], d, prefix="verified"), 0)
            self.assertEqual(list((Path(d) / "chunks").glob("verified_*.txt")), [])


class CR25PreservedRegenerateTests(unittest.TestCase):
    YAML_TEXT = (
        "proxies:\n"
        "  - name: old-vless\n"
        "    type: vless\n"
        "    server: old-vless.example.com\n"
        "    port: 443\n"
        f"    uuid: {UUID}\n"
        "    tls: true\n"
        "    servername: old-vless.example.com\n"
        "    skip-cert-verify: true\n"
        "  - name: old-trojan\n"
        "    type: trojan\n"
        "    server: old-trojan.example.com\n"
        "    port: 443\n"
        "    password: pw\n"
        "    sni: old-trojan.example.com\n"
        "    skip-cert-verify: true\n"
    )

    def test_regenerate_does_not_propagate_old_unconditional_skip_cert_verify(self):
        with tempfile.TemporaryDirectory() as d:
            yaml_path = Path(d) / "verified.yaml"
            yaml_path.write_text(self.YAML_TEXT, encoding="utf-8")
            count = regenerate_output_from_yaml(str(yaml_path), d, "verified", repo_path="o/r")
            self.assertEqual(count, 2)
            for line in (Path(d) / "verified.urls").read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                nodes = parse_content(line)
                self.assertEqual(len(nodes), 1, line)
                tls = nodes[0].raw.get("tls") or {}
                self.assertFalse(tls.get("insecure", False), line)
            self.assertNotIn("skip-cert-verify: true",
                             (Path(d) / "verified.yaml").read_text(encoding="utf-8"))
            cfg = json.loads((Path(d) / "verified.json").read_text(encoding="utf-8"))
            for ob in cfg["outbounds"]:
                if ob.get("type") in ("vless", "trojan"):
                    self.assertFalse((ob.get("tls") or {}).get("insecure", False), ob.get("tag"))

    def test_regenerate_keeps_explicit_url_allow_insecure_only(self):
        urls = (
            f"vless://{UUID}@old-vless.example.com:443?security=tls&sni=old-vless.example.com#old-vless\n"
            f"trojan://pw@old-trojan.example.com:443?sni=old-trojan.example.com&allowInsecure=1#old-trojan\n"
        )
        with tempfile.TemporaryDirectory() as d:
            yaml_path = Path(d) / "verified.yaml"
            yaml_path.write_text(self.YAML_TEXT, encoding="utf-8")
            (Path(d) / "verified.urls").write_text(urls, encoding="utf-8")
            regenerate_output_from_yaml(str(yaml_path), d, "verified", repo_path="o/r")
            parsed = {n.tag: n for line in (Path(d) / "verified.urls").read_text(encoding="utf-8").splitlines()
                      if line.strip() for n in parse_content(line)}
            self.assertFalse((parsed["old-vless"].raw.get("tls") or {}).get("insecure", False))
            self.assertTrue((parsed["old-trojan"].raw.get("tls") or {}).get("insecure", False))

    def test_regenerate_preserves_ss_plugin_from_urls(self):
        ss_userinfo = base64.urlsafe_b64encode(b"aes-128-gcm:pw").decode().rstrip("=")
        yaml_text = (
            "proxies:\n"
            "  - name: ss-node\n"
            "    type: ss\n"
            "    server: ss.example.com\n"
            "    port: 8388\n"
            "    cipher: aes-128-gcm\n"
            "    password: pw\n"
        )
        urls = f"ss://{ss_userinfo}@ss.example.com:8388?plugin=obfs-local%3Bobfs%3Dhttp#ss-node\n"
        with tempfile.TemporaryDirectory() as d:
            yaml_path = Path(d) / "verified.yaml"
            yaml_path.write_text(yaml_text, encoding="utf-8")
            (Path(d) / "verified.urls").write_text(urls, encoding="utf-8")
            self.assertEqual(regenerate_output_from_yaml(str(yaml_path), d, "verified", repo_path="o/r"), 1)
            out_lines = [line for line in (Path(d) / "verified.urls").read_text(encoding="utf-8").splitlines()
                         if line.strip()]
            self.assertEqual(len(out_lines), 1)
            self.assertIn("plugin=obfs-local%3Bobfs%3Dhttp", out_lines[0])
            parsed = parse_content(out_lines[0])[0]
            self.assertEqual(parsed.raw.get("plugin"), "obfs-local")
            self.assertEqual(parsed.raw.get("plugin_opts"), "obfs=http")

    def test_regenerate_updates_stats_and_readme_when_rebuilt_count_changes(self):
        from core.readme_updater import update_readme_stats
        from tools.regenerate_preserved_outputs import regenerate_preserved

        yaml_text = (
            "proxies:\n"
            "  - name: keep\n"
            "    type: vless\n"
            "    server: keep.example.com\n"
            "    port: 443\n"
            f"    uuid: {UUID}\n"
            "    tls: true\n"
            "    servername: keep.example.com\n"
            "  - name: dropped\n"
            "    type: vless\n"
            "    server: drop.example.com\n"
            "    port: 443\n"
            f"    uuid: {UUID}\n"
            "    tls: true\n"
            "    servername: drop.example.com\n"
            "    network: http\n"
            "    http-opts:\n"
            "      method: GET\n"
            "      path: [/dropped]\n"
            "      host: [a.example.com]\n"
        )
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "output"
            out.mkdir()
            (out / "verified.yaml").write_text(yaml_text, encoding="utf-8")
            stats: dict[str, Any] = {
                "timestamp": "2026-12-16 00:00:00",
                "sources_healthy": 1,
                "sources_total": 1,
                "nodes_verified_output": 2,
                "nodes_global_output": 0,
                "output_guard": {
                    "verified": {"preserved": True, "preserved_streak": 1,
                                 "previous_count": 2, "proposed_count": 1},
                },
            }
            (out / "stats.json").write_text(json.dumps(stats), encoding="utf-8")
            readme = Path(d) / "README.md"
            readme.write_text("# test\n", encoding="utf-8")
            update_readme_stats(str(readme), stats)
            (out / "trend_history.json").write_text(json.dumps({
                "runs": [{"timestamp": "2026-12-16 00:00:00", "nodes_verified_output": 2,
                          "nodes_global_output": 0}],
                "alerts": [],
            }), encoding="utf-8")

            result = regenerate_preserved(str(out), repo_path="o/r")
            self.assertEqual(result, {"verified": 1})
            new_stats = json.loads((out / "stats.json").read_text(encoding="utf-8"))
            self.assertEqual(new_stats["nodes_verified_output"], 1)
            readme_text = readme.read_text(encoding="utf-8")
            self.assertIn("| **verified 输出** | 1 |", readme_text)
            trend = json.loads((out / "trend_history.json").read_text(encoding="utf-8"))
            self.assertEqual(trend["runs"][-1]["nodes_verified_output"], 1)


class CR26HostnameCaseTests(unittest.TestCase):
    def test_compare_node_fields_ignores_server_hostname_case(self):
        from tools.validate_outputs import _compare_node_fields

        expected = Node("vless", "v", "V1.Example.COM", 443, {
            "uuid": UUID,
            "tls": {"enabled": True, "server_name": "V1.Example.COM"},
        })
        actual = copy.deepcopy(expected)
        actual.server = "v1.example.com"
        self.assertEqual(_compare_node_fields(expected, actual), [])

        expected_trojan = Node("trojan", "t", "Tr.Example.COM", 443, {
            "password": "pw",
            "tls": {"enabled": True, "server_name": "Tr.Example.COM"},
        })
        actual_trojan = copy.deepcopy(expected_trojan)
        actual_trojan.server = "tr.example.com"
        self.assertEqual(_compare_node_fields(expected_trojan, actual_trojan), [])

        different = copy.deepcopy(expected)
        different.server = "other.example.com"
        self.assertTrue(_compare_node_fields(expected, different))


class Arch5WorkflowValidationIsolationTests(unittest.TestCase):
    def test_update_workflow_separates_all_from_verified_global_validation(self):
        workflow = yaml.safe_load((ROOT / ".github/workflows/update.yml").read_text(encoding="utf-8"))
        steps = workflow["jobs"]["update"]["steps"]
        validate_steps = [s for s in steps if "validate_outputs.py" in str(s.get("run", ""))]
        runs = [str(s.get("run", "")) for s in validate_steps]
        self.assertTrue(any("--prefixes verified global" in run for run in runs), runs)
        self.assertTrue(any("--prefixes all" in run for run in runs), runs)
        self.assertTrue(all("--prefixes verified global all" not in run for run in runs))
        all_run = next(run for run in runs if "--prefixes all" in run)
        self.assertIn("all-valid", all_run)
        commit = next(s for s in steps if s.get("name") == "Commit & push")
        self.assertIn("all-valid", str(commit.get("run", "")))


class M07ScheduleDocTests(unittest.TestCase):
    def test_docs_explain_github_actions_cron_delay(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("13 小时", readme)
        self.assertIn("平台延迟", readme)
        self.assertNotIn("当地时间约 01:23、07:23、13:23、19:23（GitHub 的定时任务可能晚几分钟到几十分钟）", readme)
        index = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        self.assertIn("平台延迟", index)
        sources = (ROOT / "docs/sources.html").read_text(encoding="utf-8")
        self.assertIn("平台延迟", sources)


if __name__ == "__main__":
    unittest.main()
