"""PR #52 remaining fixes (H-03 / M-04 / M-06 / M-01 / M-03 / L-02) regression tests."""
from __future__ import annotations

import asyncio
import json
import socket
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from typing import Any, cast
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.fetcher import Source
from core.generator import write_outputs
from core.parser import Node
from core.tester import TestResult

ROOT = Path(__file__).resolve().parents[1]
UUID = "11111111-1111-1111-1111-111111111111"


def _node(tag: str, index: int = 0) -> Node:
    return Node("vless", tag, f"node{index}.example.com", 443, {"uuid": UUID})


def _args(output_dir: str, **overrides):
    defaults = {
        "sources": "config/sources.yaml",
        "output_dir": output_dir,
        "repo": "o/r",
        "branch": "main",
        "fetch_concurrency": 1,
        "fetch_timeout": 1,
        "fetch_overall_timeout": 2,
        "quality_filter": False,
        "max_per_server": 0,
        "tcp_check": False,
        "tcp_concurrency": 1,
        "tcp_timeout": 0.1,
        "test_limit": 0,
        "real_test": True,
        "top_n": 10,
        "global_output": True,
        "min_retain_ratio": 0.5,
        "all_output_mode": "full",
        "lightweight_probe": False,
        "readme_path": "",
        "singbox": __file__,
        "test_concurrency": 1,
        "startup_wait": 0,
        "test_timeout": 0.1,
        "min_latency": 0,
        "china_check": True,
        "china_check_max": 10,
    }
    defaults.update(overrides)
    return SimpleNamespace(**defaults)


class FakeWriter:
    def close(self):
        pass

    async def wait_closed(self):
        pass


def _make_fetch_result(source, nodes):
    return type("FetchResult", (), {"source": source, "success": True, "nodes": nodes})()


class H03VerifiedOutputGuardTests(unittest.TestCase):
    def test_china_check_failure_never_publishes_unverified_after_streak(self):
        """4th consecutive china-check failure must still preserve previous verified."""
        import main as m

        old_nodes = [_node(f"old-{i}", i) for i in range(3)]
        new_nodes = [_node(f"new-{i}", i + 10) for i in range(2)]
        source = Source(url="https://example.com/sub.txt", name="mock-source")

        class PassingTester:
            def __init__(self, *args, **kwargs):
                pass

            async def test_all(self, nodes):
                return [TestResult(node=n, success=True, latency_ms=50 + i, jitter_ms=0,
                                   speed_kbps=100.0) for i, n in enumerate(nodes)]

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [_make_fetch_result(source, new_nodes)]

        async def fake_geo(nodes):
            return {}

        async def fake_china(valid, max_checks=200, cache_path=""):
            return {}

        with tempfile.TemporaryDirectory() as d:
            write_outputs(old_nodes, d, prefix="verified", repo_path="o/r")
            write_outputs(old_nodes, d, prefix="global", repo_path="o/r")
            args = _args(d)
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo), \
                 patch("core.tester.SingBoxTester", PassingTester), \
                 patch("core.globalping.check_china_reachability", fake_china):
                for _ in range(4):
                    asyncio.run(m.run(args))
            verified_text = (Path(d) / "verified.urls").read_text(encoding="utf-8")
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        self.assertIn("old-0", verified_text)
        self.assertNotIn("new-0", verified_text)
        self.assertEqual(stats["nodes_verified_output"], 3)
        self.assertTrue(stats["output_guard"]["verified"]["preserved"])
        self.assertEqual(stats["output_guard"]["verified"]["reason"], "china_check_failed")

    def test_degraded_tcp_mode_does_not_overwrite_verified_with_tcp_nodes(self):
        import main as m

        old_nodes = [_node("old-0", 0)]
        new_nodes = [_node("new-0", 10), _node("new-1", 11)]
        source = Source(url="https://example.com/sub.txt", name="mock-source")

        class FailingTester:
            def __init__(self, *args, **kwargs):
                pass

            async def test_all(self, nodes):
                return [TestResult(node=n, success=False, error="timeout") for n in nodes]

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [_make_fetch_result(source, new_nodes)]

        async def fake_geo(nodes):
            return {}

        with tempfile.TemporaryDirectory() as d:
            write_outputs(old_nodes, d, prefix="verified", repo_path="o/r")
            write_outputs(old_nodes, d, prefix="global", repo_path="o/r")
            args = _args(d)
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo), \
                 patch("core.tester.SingBoxTester", FailingTester):
                asyncio.run(m.run(args))
            verified_text = (Path(d) / "verified.urls").read_text(encoding="utf-8")
            global_text = (Path(d) / "global.urls").read_text(encoding="utf-8")
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        self.assertIn("old-0", verified_text)
        self.assertNotIn("new-0", verified_text)
        self.assertIn("old-0", global_text)
        self.assertNotIn("new-0", global_text)
        self.assertTrue(stats["output_guard"]["verified"]["preserved"])
        self.assertEqual(stats["output_guard"]["verified"]["reason"], "degraded_mode")
        self.assertTrue(stats["output_guard"]["global"]["preserved"])

    def test_degraded_mode_without_previous_outputs_writes_empty_not_tcp_nodes(self):
        import main as m

        new_nodes = [_node("new-0", 10), _node("new-1", 11)]
        source = Source(url="https://example.com/sub.txt", name="mock-source")

        class FailingTester:
            def __init__(self, *args, **kwargs):
                pass

            async def test_all(self, nodes):
                return [TestResult(node=n, success=False, error="timeout") for n in nodes]

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [_make_fetch_result(source, new_nodes)]

        async def fake_geo(nodes):
            return {}

        with tempfile.TemporaryDirectory() as d:
            args = _args(d)
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo), \
                 patch("core.tester.SingBoxTester", FailingTester):
                asyncio.run(m.run(args))
            verified_text = (Path(d) / "verified.urls").read_text(encoding="utf-8")
            global_text = (Path(d) / "global.urls").read_text(encoding="utf-8")
        self.assertEqual(verified_text.strip(), "")
        self.assertEqual(global_text.strip(), "")


class M04SsrfTests(unittest.TestCase):
    def test_validate_fetch_url_blocks_private_and_non_http(self):
        from core.fetcher import validate_fetch_url

        blocked = [
            "http://127.0.0.1/x",
            "http://10.0.0.5/x",
            "http://169.254.169.254/latest/meta-data/",
            "http://192.168.1.1/x",
            "http://[::1]/x",
            "http://[::ffff:127.0.0.1]/x",
            "http://localhost:8080/x",
            "ftp://example.com/file",
            "file:///etc/passwd",
        ]
        for url in blocked:
            with self.subTest(url=url):
                self.assertIsNotNone(validate_fetch_url(url))
        for url in ("https://example.com/sub", "http://8.8.8.8/x"):
            with self.subTest(url=url):
                self.assertIsNone(validate_fetch_url(url))

    def test_redirect_target_rejects_private_and_non_http(self):
        from core.fetcher import resolve_redirect_target

        target, err = resolve_redirect_target("https://example.com/a", "/next")
        self.assertIsNone(err)
        self.assertEqual(target, "https://example.com/next")
        target, err = resolve_redirect_target("https://example.com/a", "https://cdn.example.com/x")
        self.assertIsNone(err)
        self.assertEqual(target, "https://cdn.example.com/x")
        for location in ("http://127.0.0.1/secret", "http://10.0.0.1/x",
                         "file:///etc/passwd", "ftp://example.com/x", "http://[::1]/x"):
            with self.subTest(location=location):
                target, err = resolve_redirect_target("https://example.com/a", location)
                self.assertIsNone(target)
                self.assertIsNotNone(err)

    def test_fetch_one_blocks_redirect_to_private_host(self):
        from core.fetcher import _fetch_one

        class FakeResp:
            status = 302
            headers = {"Location": "http://127.0.0.1/secret"}

            async def __aenter__(self):
                return self

            async def __aexit__(self, *args):
                return False

        class FakeSession:
            def __init__(self):
                self.requested = []

            def get(self, url, **kwargs):
                self.requested.append(url)
                return FakeResp()

        session: Any = FakeSession()
        ok, content, size = asyncio.run(_fetch_one(session, "https://example.com/list", timeout=1, retries=0))
        self.assertFalse(ok)
        self.assertIn("blocked", content.lower())
        self.assertEqual(size, 0)
        self.assertEqual(session.requested, ["https://example.com/list"])

    def test_fetch_one_follows_safe_redirect_chain(self):
        from core.fetcher import _fetch_one

        class FakeContent:
            def __init__(self, data: bytes):
                self.data = data

            async def iter_chunked(self, size: int):
                if self.data:
                    yield self.data

        class FakeResp:
            def __init__(self, status, headers=None, body=b""):
                self.status = status
                self.headers = headers or {}
                self.content = FakeContent(body)

            async def __aenter__(self):
                return self

            async def __aexit__(self, *args):
                return False

        class FakeSession:
            def __init__(self):
                self.requested = []

            def get(self, url, **kwargs):
                self.requested.append(url)
                if url == "https://example.com/start":
                    return FakeResp(302, {"Location": "/final"})
                return FakeResp(200, body=b"hello")

        session: Any = FakeSession()
        ok, content, size = asyncio.run(_fetch_one(session, "https://example.com/start", timeout=1, retries=0))
        self.assertTrue(ok, content)
        self.assertEqual(content, "hello")
        self.assertEqual(size, 5)
        self.assertEqual(session.requested, ["https://example.com/start", "https://example.com/final"])

    def test_safe_resolver_blocks_private_ip_results(self):
        from core.fetcher import SsrfBlockedError, SsrfBlockingResolver

        class FakeInner:
            def __init__(self, host):
                self.host = host

            async def resolve(self, host, port=0, family=socket.AF_INET):
                return [{"hostname": host, "host": self.host, "port": port, "family": family,
                         "proto": socket.IPPROTO_TCP, "flags": 0}]

            async def close(self):
                pass

        bad = SsrfBlockingResolver(cast(Any, FakeInner("10.0.0.1")))
        with self.assertRaises(SsrfBlockedError):
            asyncio.run(bad.resolve("evil.example", 443))
        good = SsrfBlockingResolver(cast(Any, FakeInner("93.184.216.34")))
        result = asyncio.run(good.resolve("example.com", 443))
        self.assertEqual(result[0]["host"], "93.184.216.34")

    def test_list_source_skips_private_and_non_http_sub_urls(self):
        from core.fetcher import fetch_source

        seen: list[str] = []

        async def fake_fetch_one(session, url, timeout=15, retries=2):
            seen.append(url)
            if url == "https://list.example/sub":
                return True, ("http://127.0.0.1/private\n"
                              "file:///etc/passwd\n"
                              "https://good.example/sub\n"), 60
            if url == "https://good.example/sub":
                return True, f"vless://{UUID}@good.example:443?security=tls&sni=good.example#good\n", 80
            raise AssertionError(f"unexpected fetch: {url}")

        src = Source(url="https://list.example/sub", name="list", kind="list")
        with patch("core.fetcher._fetch_one", fake_fetch_one):
            result = asyncio.run(fetch_source(cast(Any, object()), src))
        self.assertTrue(result.success, result.error)
        self.assertEqual([n.tag for n in result.nodes], ["good"])
        self.assertNotIn("http://127.0.0.1/private", seen)
        self.assertNotIn("file:///etc/passwd", seen)
        self.assertEqual(seen, ["https://list.example/sub", "https://good.example/sub"])

    def test_tcp_check_connects_to_resolved_ip_not_hostname(self):
        import main as m

        async def fake_resolve_safe(server, port, timeout):
            if server == "ssrf.example":
                return "ssrf", []
            return "ok", ["93.184.216.34"]

        connected: list[tuple[str, int]] = []

        async def fake_open_connection(host, port):
            connected.append((host, port))
            return object(), FakeWriter()

        nodes = [
            Node("http", "blocked", "ssrf.example", 80, {}),
            Node("http", "ok", "public.example", 80, {}),
        ]
        errors: dict[str, int] = {}

        with patch("main._resolve_safe_ips", fake_resolve_safe), \
             patch("asyncio.open_connection", fake_open_connection):
            results = asyncio.run(m.tcp_check_batch(nodes, concurrency=2, timeout=1, error_counts=errors))
        self.assertEqual([n.tag for n, _, _ in results], ["ok"])
        self.assertEqual(results[0][2], "93.184.216.34")
        self.assertEqual(connected, [("93.184.216.34", 80)])
        self.assertEqual(errors.get("SSRFBlocked"), 1)


class M03RetainRatioTests(unittest.TestCase):
    def test_should_preserve_boundary_has_no_integer_truncation(self):
        import main as m

        self.assertTrue(m.should_preserve_previous_output(19, 39, 0.5))
        self.assertFalse(m.should_preserve_previous_output(20, 39, 0.5))
        self.assertTrue(m.should_preserve_previous_output(1, 3, 0.5))
        self.assertTrue(m.should_preserve_previous_output(0, 1, 0.5))
        self.assertFalse(m.should_preserve_previous_output(5, 10, 0.5))
        self.assertFalse(m.should_preserve_previous_output(70, 100, 0.7))

    def test_argparse_default_min_retain_ratio_is_0_5(self):
        import main as m

        args = m.build_parser().parse_args([])
        self.assertEqual(args.min_retain_ratio, 0.5)


class M06SupplyChainTests(unittest.TestCase):
    def test_workflows_pin_versions_and_verify_sha256(self):
        ci = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        update = (ROOT / ".github/workflows/update.yml").read_text(encoding="utf-8")
        sb_sha = "24cadd90f6907ea0c5786a7dd61a3bfc1aa6b6fd0c4455fcf8737b57f6018f33"
        mh_sha = "1230ba33f77f9da3a79583a4ebaacf12c4fb61884a4e9f178e96ced3f685f72a"
        for name, text in (("ci.yml", ci), ("update.yml", update)):
            with self.subTest(workflow=name):
                self.assertIn("v1.14.9", text)
                self.assertIn(sb_sha, text)
                self.assertIn("v1.19.35", text)
                self.assertIn(mh_sha, text)
                self.assertIn("sha256sum -c -", text)
        self.assertNotIn("releases/latest", update)
        self.assertNotIn("Get sing-box version", update)

    def test_frontend_vendors_yaml_instead_of_esm_sh(self):
        index = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        self.assertNotIn("esm.sh", index)
        self.assertIn("./vendor/js-yaml.mjs", index)
        vendor = ROOT / "docs/vendor/js-yaml.mjs"
        self.assertTrue(vendor.exists())
        text = vendor.read_text(encoding="utf-8")
        self.assertIn("js-yaml 4.1.0", text)


class M01SourceStateSyncTests(unittest.TestCase):
    def test_update_workflow_commits_auto_disabled_sources(self):
        update = (ROOT / ".github/workflows/update.yml").read_text(encoding="utf-8")
        self.assertIn("git add output/ README.md config/sources.yaml", update)

    def test_stats_count_only_enabled_sources_and_report_disabled_count(self):
        import main as m

        enabled = Source(url="https://enabled.example/sub", name="enabled")
        disabled = Source(url="https://disabled.example/sub", name="disabled", enabled=False)
        node = Node("http", "mock", "8.8.8.8", 8080, {})
        fetch_result = type("FetchResult", (), {
            "source": enabled, "success": True, "nodes": [node],
        })()

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [fetch_result]

        async def fake_geo(nodes):
            return {}

        with tempfile.TemporaryDirectory() as d:
            args = _args(d, real_test=False, global_output=False, china_check=False)
            with patch("main.load_sources", return_value=[enabled, disabled]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        self.assertEqual(stats["sources_total"], 1)
        self.assertEqual(stats["sources_healthy"], 1)
        self.assertEqual(stats["sources_disabled"], 1)


class L02DocsTests(unittest.TestCase):
    def test_security_md_concurrency_matches_75(self):
        security = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
        self.assertIn("真测 75 并发", security)
        self.assertNotIn("真测 50 并发", security)


if __name__ == "__main__":
    unittest.main()
