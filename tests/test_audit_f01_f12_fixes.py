"""全仓收底审计 F-01~F-09 + F-12 回归测试。

覆盖：
- F-01 cn-block 复测节点并入 results 与评分后按 top_n 截断，extra 统计实际写入数
- F-02 来源连续死亡次数跨轮继承，清理建议以主流程最新计数为准（无记录时回退审计）
- F-03 tag 去重与保留名（direct/proxy/🚀 Proxy/地区组）冲突，真实客户端校验
- F-04 tcp_check_batch 返回已验证 IP，SingBoxTester 构建配置前 pin IP 并保留 SNI/Host
- F-05/F-12 all.* 国旗前缀与 lat==0 前缀
- F-07 geo_flag_map 域名解析上限
- F-08 ignore_protocols/blocked.ports 为 null 时的边界
- F-09 fetch_all 总超时为未完成源补失败记录
"""
from __future__ import annotations

import asyncio
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import yaml

from core.fetcher import FetchResult, Source, fetch_all, load_sources
from core.filtering import filter_rule_reasons
from core.generator import _prepare_nodes, write_outputs
from core.parser import Node, parse_content
from core.stats import build_source_scores
from core.tester import TestResult

ROOT = Path(__file__).resolve().parents[1]
UUID = "11111111-1111-1111-1111-111111111111"


def _find_client_bin(env_name: str, name: str) -> str | None:
    explicit = os.environ.get(env_name)
    candidates = [explicit] if explicit else []
    candidates += [str(ROOT / name), str(ROOT / f"bin/{name}"), shutil.which(name)]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    return None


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
        "min_retain_ratio": 0,
        "all_output_mode": "light",
        "lightweight_probe": False,
        "readme_path": "",
        "singbox": __file__,
        "test_concurrency": 1,
        "startup_wait": 0,
        "test_timeout": 0.1,
        "min_latency": 0,
        "china_check": False,
        "china_check_max": 10,
    }
    defaults.update(overrides)
    return SimpleNamespace(**defaults)


def _fetch_result(source, nodes, success=True):
    return SimpleNamespace(source=source, success=success, nodes=nodes)


class F01CnBlockMergeTests(unittest.TestCase):
    def _run_scenario(self, *, top_n: int, retry_latency: float):
        import main as m

        source = Source(url="https://example.com/sub.txt", name="mock-source")
        overseas = [Node("vless", f"overseas-{i}", f"8.8.4.{i}", 443, {"uuid": f"{UUID}-{i}"}) for i in range(1, 5)]
        retry_node = Node("vless", "retry-node", "8.8.4.9", 443, {"uuid": f"{UUID}-9"})
        fetch_result = _fetch_result(source, [*overseas, retry_node])

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [fetch_result]

        async def fake_geo_flag_map(nodes):
            return {}

        class FakeTester:
            def __init__(self, *args, skip_target_kinds=None, **kwargs):
                self.skip = set(skip_target_kinds or [])

            async def test_all(self, nodes):
                out = []
                for n in nodes:
                    if "cn-block" in self.skip:
                        if n.tag == "retry-node":
                            out.append(TestResult(node=n, success=True, latency_ms=retry_latency,
                                                  jitter_ms=0, speed_kbps=300.0))
                        else:
                            out.append(TestResult(node=n, success=False, error="cn-block:status=403"))
                    elif n.tag == "retry-node":
                        out.append(TestResult(node=n, success=False, error="cn-block:status=403"))
                    else:
                        out.append(TestResult(node=n, success=True, latency_ms=300, jitter_ms=0,
                                              speed_kbps=500.0))
                return out

        with tempfile.TemporaryDirectory() as d:
            args = _args(d, top_n=top_n, global_output=True)
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map), \
                 patch("core.tester.SingBoxTester", FakeTester):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
            global_urls = (Path(d) / "global.urls").read_text(encoding="utf-8")
            verified_urls = (Path(d) / "verified.urls").read_text(encoding="utf-8")
        return stats, global_urls, verified_urls

    def test_retry_success_enters_scored_ranking_and_results(self):
        stats, global_urls, verified_urls = self._run_scenario(top_n=3, retry_latency=35)
        lines = [line for line in global_urls.splitlines() if line.strip()]
        self.assertEqual(len(lines), 3)
        self.assertIn("retry-node", global_urls)
        self.assertNotIn("retry-node", verified_urls)
        self.assertEqual(stats["nodes_global_output"], 3)
        self.assertEqual(stats["nodes_global_extra_from_cn_block"], 1)
        self.assertEqual(stats["top_scores"][0]["tag"], "retry-node")
        self.assertEqual(stats["source_pass_rate"]["mock-source"], {"pass": 5, "fail": 0})
        self.assertEqual(stats["protocol_pass_rate"]["vless"], {"pass": 5, "fail": 0})

    def test_retry_success_outside_top_n_is_not_counted_as_written(self):
        stats, global_urls, _ = self._run_scenario(top_n=1, retry_latency=900)
        lines = [line for line in global_urls.splitlines() if line.strip()]
        self.assertEqual(len(lines), 1)
        self.assertNotIn("retry-node", global_urls)
        self.assertEqual(stats["nodes_global_output"], 1)
        self.assertEqual(stats["nodes_global_extra_from_cn_block"], 0)

    def _run_retry_only(self, *, retry_node, prefix):
        import main as m

        source = Source(url="https://example.com/sub.txt", name="mock-source")
        fetch_result = _fetch_result(source, [retry_node])

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [fetch_result]

        async def fake_geo_flag_map(nodes):
            return {}

        class FakeTester:
            def __init__(self, *args, skip_target_kinds=None, **kwargs):
                self.skip = set(skip_target_kinds or [])

            async def test_all(self, nodes):
                if "cn-block" in self.skip:
                    return [TestResult(node=n, success=True, latency_ms=35, jitter_ms=0,
                                       speed_kbps=300.0) for n in nodes]
                return [TestResult(node=n, success=False, error="cn-block:status=403") for n in nodes]

        with tempfile.TemporaryDirectory() as d:
            old_node = Node("vless", f"old-{prefix}", "8.8.8.8", 443, {"uuid": f"{UUID}-old"})
            write_outputs([old_node], d, prefix=prefix, repo_path="o/r")
            prev_urls = (Path(d) / f"{prefix}.urls").read_text(encoding="utf-8")
            (Path(d) / "stats.json").write_text(json.dumps({
                "output_guard": {prefix: {"preserved": True, "preserved_streak": 3}},
            }), encoding="utf-8")
            args = _args(d, top_n=10, min_retain_ratio=0, global_output=True)
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map), \
                 patch("core.tester.SingBoxTester", FakeTester):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
            prefix_urls = (Path(d) / f"{prefix}.urls").read_text(encoding="utf-8")
            global_urls = (Path(d) / "global.urls").read_text(encoding="utf-8")
        return prev_urls, prefix_urls, global_urls, stats

    def test_retry_only_success_keeps_verified_degraded_protection(self):
        retry_node = Node("vless", "retry-only", "8.8.4.9", 443, {"uuid": UUID})
        prev_urls, verified_urls, global_urls, stats = self._run_retry_only(
            retry_node=retry_node, prefix="verified"
        )
        self.assertEqual(verified_urls, prev_urls)
        self.assertTrue(stats["output_guard"]["verified"]["preserved"])
        self.assertEqual(stats["output_guard"]["verified"]["reason"], "degraded_mode")
        self.assertIn("retry-only", global_urls)

    def test_retry_only_plaintext_success_keeps_global_degraded_protection(self):
        retry_node = Node("http", "plain-retry", "8.8.4.9", 8080, {})
        prev_urls, global_urls, _, stats = self._run_retry_only(
            retry_node=retry_node, prefix="global"
        )
        self.assertEqual(global_urls, prev_urls)
        self.assertTrue(stats["output_guard"]["global"]["preserved"])
        self.assertEqual(stats["output_guard"]["global"]["reason"], "degraded_mode")


class F02ConsecutiveDeadTests(unittest.TestCase):
    def test_load_source_dead_counts_reads_previous_stats(self):
        from core.stats import load_source_dead_counts

        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "stats.json").write_text(json.dumps({
                "source_scores": {"a": {"consecutive_dead": 3}, "b": {"score": 0.5}},
            }), encoding="utf-8")
            self.assertEqual(load_source_dead_counts(d), {"a": 3, "b": 0})

    def test_load_source_dead_counts_reads_output_dir_outside_cwd_and_temp(self):
        from core.stats import load_source_dead_counts

        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "stats.json").write_text(json.dumps({
                "source_scores": {"a": {"consecutive_dead": 3}},
            }), encoding="utf-8")
            with patch("core.path_safety._allowed_roots", return_value=(Path("/nonexistent-root"),)):
                self.assertEqual(load_source_dead_counts(d), {"a": 3})

    def test_load_source_dead_counts_rejects_stats_symlink_escape(self):
        from core.stats import load_source_dead_counts

        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / "stats.json"
            target.write_text(json.dumps({
                "source_scores": {"a": {"consecutive_dead": 9}},
            }), encoding="utf-8")
            (Path(d) / "stats.json").symlink_to(target)
            with patch("core.path_safety._allowed_roots", return_value=(Path("/nonexistent-root"),)):
                self.assertEqual(load_source_dead_counts(d), {})

    def test_failed_source_dead_count_increments_across_runs(self):
        import main as m

        source = Source(url="https://dead.example/sub", name="dead-source")
        failing = _fetch_result(source, [], success=False)

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [failing]

        async def fake_geo_flag_map(nodes):
            return {}

        with tempfile.TemporaryDirectory() as d:
            args = _args(d, real_test=False, global_output=False, all_output_mode="light")
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map):
                asyncio.run(m.run(args))
                first = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
                asyncio.run(m.run(args))
                second = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        self.assertEqual(first["source_scores"]["dead-source"]["consecutive_dead"], 1)
        self.assertEqual(second["source_scores"]["dead-source"]["consecutive_dead"], 2)
        self.assertEqual(second["source_scores"]["dead-source"]["recommendation"], "disable-candidate")

    def test_dead_count_two_reaches_disable_candidate(self):
        scores = build_source_scores({"dead": 0}, {}, {"dead": 2})
        self.assertEqual(scores["dead"]["recommendation"], "disable-candidate")

    def test_cleanup_skips_stale_audit_dead_count_after_newer_success(self):
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        stats = {"source_scores": {"src": {"score": 0.8, "recommendation": "prefer", "tested": 10,
                                            "pass_rate": 0.9, "consecutive_dead": 0}}}
        audit = {"sources": [{"name": "src", "url": "https://example.com/a", "consecutive_dead": 3,
                               "nodes": 5, "ok": True}]}
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual(suggestions["disable"], [])
        row = next(r for r in suggestions["prefer"] if r["name"] == "src")
        self.assertEqual(row["consecutive_dead"], 0)

    def test_cleanup_uses_latest_pipeline_count_not_stitched_audit_chain(self):
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        # 上一轮审计失败、主流程随后成功；本轮两者都失败：
        # 主流程只累计 1，审计链还停在上一轮旧值 +1 = 2，不能取 max 拼成一段
        stats = {"source_scores": {"src": {"score": 0.4, "recommendation": "observe", "tested": 2,
                                            "pass_rate": 0.0, "consecutive_dead": 1}}}
        audit = {"sources": [{"name": "src", "url": "https://example.com/a", "consecutive_dead": 2,
                               "nodes": 0}]}
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual(suggestions["disable"], [])
        row = next(r for r in suggestions["observe"] if r["name"] == "src")
        self.assertEqual(row["consecutive_dead"], 1)

    def test_cleanup_falls_back_to_audit_when_source_missing_from_stats(self):
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        stats = {"source_scores": {}}
        audit = {"sources": [{"name": "src", "url": "https://example.com/a", "consecutive_dead": 2,
                               "nodes": 0}]}
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual([r["consecutive_dead"] for r in suggestions["disable"]], [2])


class F03UniqueTagTests(unittest.TestCase):
    def test_prepare_nodes_disambiguates_suffix_collisions_and_reserved_names(self):
        names = ["A", "A", "A#1", "direct", "proxy", "♻️ Auto", "🚀 Proxy", "🇭🇰 香港", "其他",
                 "DIRECT", "REJECT", "REJECT-DROP", "COMPATIBLE", "PASS", "PASS-RULE"]
        nodes = [Node("vless", name, f"1.1.1.{i + 1}", 443, {"uuid": f"{UUID}-{i}"}) for i, name in enumerate(names)]
        prepared = _prepare_nodes(nodes)
        tags = [n.tag for n in prepared]
        self.assertEqual(len(tags), len(set(tags)))
        reserved = {"direct", "proxy", "♻️ Auto", "🚀 Proxy", "🇭🇰 香港", "其他",
                    "DIRECT", "REJECT", "REJECT-DROP", "COMPATIBLE", "PASS", "PASS-RULE"}
        self.assertFalse(set(tags) & reserved)

    def test_generated_outputs_with_colliding_names_pass_real_clients(self):
        sb = _find_client_bin("SINGBOX_BIN", "sing-box")
        mh = _find_client_bin("MIHOMO_BIN", "mihomo")
        if not sb or not mh:
            self.skipTest("sing-box/mihomo binary not found")
        names = ["A", "A", "A#1", "direct", "DIRECT", "REJECT", "PASS-RULE",
                 "🚀 Proxy", "🇭🇰 香港", "🇭🇰 香港-2"]
        nodes = [Node("vless", name, f"93.184.216.{i + 1}", 443, {"uuid": f"{UUID}-{i}"}) for i, name in enumerate(names)]
        with tempfile.TemporaryDirectory() as d:
            write_outputs(nodes, d, prefix="t", repo_path="o/r")
            proc = subprocess.run([sb, "check", "-c", str(Path(d) / "t.json")],
                                  capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            home = Path(d) / "mihomo-home"
            home.mkdir()
            proc2 = subprocess.run([mh, "-t", "-f", str(Path(d) / "t.yaml"), "-d", str(home)],
                                   capture_output=True, text=True)
            self.assertEqual(proc2.returncode, 0, proc2.stdout + proc2.stderr)


class F04PinVerifiedIpTests(unittest.TestCase):
    def test_tcp_check_batch_returns_verified_ip(self):
        import main as m

        class FakeWriter:
            def close(self):
                pass

            async def wait_closed(self):
                pass

        async def fake_resolve_safe(server, port, timeout):
            return "ok", ["93.184.216.34"]

        async def fake_open_connection(host, port):
            return object(), FakeWriter()

        node = Node("vless", "domain-node", "rebind.example", 443, {"uuid": UUID})
        errors: dict[str, int] = {}
        with patch("main._resolve_safe_ips", fake_resolve_safe), \
             patch("asyncio.open_connection", fake_open_connection):
            results = asyncio.run(m.tcp_check_batch([node], concurrency=1, timeout=1, error_counts=errors))
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][0].tag, "domain-node")
        self.assertEqual(results[0][2], "93.184.216.34")

    def test_tester_pins_verified_ip_and_keeps_sni_and_host(self):
        from core.tester import SingBoxTester, pin_node_to

        url = (
            "vless://00000000-0000-0000-0000-000000000001@node.example:443"
            "?encryption=none&security=tls&sni=cert.example&type=ws&path=%2Fws#ws-node"
        )
        node = parse_content(url)[0]
        pinned = pin_node_to(node, "93.184.216.34")
        self.assertEqual(pinned.server, "93.184.216.34")
        self.assertEqual(pinned.raw["tls"]["server_name"], "cert.example")
        self.assertEqual(pinned.raw["transport"]["headers"]["Host"], "node.example:443")
        self.assertEqual(node.server, "node.example")

        captured = []

        def fake_build_config(candidate, port):
            captured.append(candidate)
            return None

        tester = SingBoxTester(sb_path=__file__, verified_ips={node.fingerprint(): "93.184.216.34"})
        with patch("core.tester.build_singbox_config", fake_build_config):
            asyncio.run(tester.test_one(node))
        self.assertEqual(len(captured), 1)
        self.assertEqual(captured[0].server, "93.184.216.34")
        self.assertEqual(captured[0].raw["tls"]["server_name"], "cert.example")

    def test_pin_httpupgrade_default_host_matches_singbox(self):
        from core.tester import pin_node_to

        tls_node = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node.example:443"
            "?encryption=none&security=tls&sni=cert.example&type=httpupgrade&path=%2Fup#up-tls"
        )[0]
        pinned_tls = pin_node_to(tls_node, "93.184.216.34")
        self.assertEqual(pinned_tls.raw["transport"]["host"], "cert.example")

        plain = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node.example:8080"
            "?encryption=none&type=httpupgrade&path=%2Fup#up-plain"
        )[0]
        pinned_plain = pin_node_to(plain, "93.184.216.34")
        self.assertEqual(pinned_plain.raw["transport"]["host"], "node.example:8080")

        explicit = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node.example:8080"
            "?encryption=none&type=httpupgrade&path=%2Fup&host=cdn.example.com#up-explicit"
        )[0]
        self.assertEqual(
            pin_node_to(explicit, "93.184.216.34").raw["transport"]["host"], "cdn.example.com"
        )

    def test_pin_h2_no_tls_default_host_keeps_bracketed_ipv6(self):
        from core.tester import pin_node_to

        node = Node("vless", "h2-v6", "2001:db8::1", 8080, {
            "uuid": UUID, "transport": {"type": "h2", "host": [], "path": "/h2"},
        })
        pinned = pin_node_to(node, "93.184.216.34")
        self.assertEqual(pinned.raw["transport"]["host"], ["[2001:db8::1]"])

    def test_pin_skips_no_tls_grpc_and_keeps_tls_grpc(self):
        from core.tester import SingBoxTester, pin_node_to

        plain = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node.example:8080"
            "?encryption=none&type=grpc&serviceName=svc#grpc-plain"
        )[0]
        pinned_plain = pin_node_to(plain, "93.184.216.34")
        self.assertEqual(pinned_plain.server, "node.example")

        tls_node = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node.example:443"
            "?encryption=none&security=tls&sni=grpc.example&type=grpc&serviceName=svc#grpc-tls"
        )[0]
        pinned_tls = pin_node_to(tls_node, "93.184.216.34")
        self.assertEqual(pinned_tls.server, "93.184.216.34")
        self.assertEqual(pinned_tls.raw["tls"]["server_name"], "grpc.example")

        captured = []

        def fake_build_config(candidate, port):
            captured.append(candidate)
            return None

        tester = SingBoxTester(sb_path=__file__, verified_ips={plain.fingerprint(): "93.184.216.34"})
        with patch("core.tester.build_singbox_config", fake_build_config):
            plain_result = asyncio.run(tester.test_one(plain))
        self.assertEqual(captured, [])
        self.assertEqual(plain_result.error, "ssrf:unpinned-no-tls-grpc")

        tls_tester = SingBoxTester(sb_path=__file__, verified_ips={tls_node.fingerprint(): "93.184.216.34"})
        with patch("core.tester.build_singbox_config", fake_build_config):
            asyncio.run(tls_tester.test_one(tls_node))
        self.assertEqual(len(captured), 1)
        self.assertEqual(captured[0].server, "93.184.216.34")
        self.assertEqual(captured[0].raw["tls"]["server_name"], "grpc.example")


class F05F12FlagPrefixTests(unittest.TestCase):
    def test_build_output_nodes_keeps_flag_prefix_when_latency_zero(self):
        import main as m

        node = Node("vless", "plain-name", "8.8.8.8", 443, {"uuid": UUID})
        out = m.build_output_nodes([(node, 0.0, 0.0)], {"8.8.8.8": "🇺🇸"}, 10)
        self.assertEqual(out[0].tag, "🇺🇸 plain-name")
        out2 = m.build_output_nodes([(node, 120.0, 0.0)], {"8.8.8.8": "🇺🇸"}, 10)
        self.assertEqual(out2[0].tag, "🇺🇸 [120.0ms] plain-name")

    def test_apply_flag_prefixes_adds_missing_flags_only(self):
        import main as m

        nodes = [
            Node("vless", "plain", "8.8.8.8", 443, {"uuid": "1"}),
            Node("vless", "🇯🇵 already", "8.8.8.9", 443, {"uuid": "2"}),
            Node("vless", "unknown", "8.8.8.10", 443, {"uuid": "3"}),
        ]
        out = m.apply_flag_prefixes(nodes, {"8.8.8.8": "🇺🇸", "8.8.8.9": "🇺🇸"})
        self.assertEqual([n.tag for n in out], ["🇺🇸 plain", "🇯🇵 already", "unknown"])

    def test_all_output_carries_flag_prefix_from_geo_map(self):
        import main as m

        source = Source(url="https://example.com/sub.txt", name="mock-source")
        node = Node("vless", "plain-name", "8.8.8.8", 443, {"uuid": UUID})
        fetch_result = _fetch_result(source, [node])

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [fetch_result]

        async def fake_geo_flag_map(nodes):
            return {"8.8.8.8": "🇺🇸"}

        with tempfile.TemporaryDirectory() as d:
            args = _args(d, real_test=False, global_output=False, all_output_mode="full")
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map):
                asyncio.run(m.run(args))
            urls = (Path(d) / "all.urls").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(urls), 1)
        self.assertEqual(parse_content(urls[0])[0].tag, "🇺🇸 plain-name")


class F07GeoResolveLimitTests(unittest.TestCase):
    def test_geo_flag_map_respects_max_domain_resolves(self):
        from core.geo import geo_flag_map

        nodes = [Node("vless", f"n{i}", f"d{i}.example", 443, {"uuid": UUID}) for i in range(300)]
        calls: list[str] = []

        async def fake_resolve(server, timeout=1.0):
            calls.append(server)
            return ""

        with tempfile.TemporaryDirectory() as d, patch("core.geo._resolve_server", fake_resolve):
            asyncio.run(geo_flag_map(
                nodes, max_queries=1000, max_domain_resolves=50,
                cache_path=str(Path(d) / "geo_cache.json"),
            ))
        self.assertEqual(len(calls), 50)


class F08NullConfigBoundaryTests(unittest.TestCase):
    def test_load_sources_treats_null_ignore_protocols_as_empty(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "sources.yaml"
            path.write_text(
                "sources:\n- url: https://example.com/sub\n  name: null-proto\n  ignore_protocols:\n",
                encoding="utf-8",
            )
            sources = load_sources(str(path))
        self.assertEqual(sources[0].ignore_protocols, set())

    def test_filter_rule_reasons_treats_null_blocked_ports_as_empty(self):
        rules = {"enabled": True, "mode": "block", "blocked": {"ports": None}}
        node = Node("vless", "t", "1.1.1.1", 443, {"uuid": UUID})
        self.assertEqual(filter_rule_reasons(node, rules), [])


class F09FetchAllTimeoutTests(unittest.TestCase):
    def test_fetch_all_returns_timeout_failure_record_for_unfinished_sources(self):
        async def fake_fetch_source(session, src, timeout):
            if src.name == "slow":
                await asyncio.sleep(2)
            return SimpleNamespace(source=src, success=True, nodes=[], error="")

        sources = [
            Source(url="https://fast.example", name="fast"),
            Source(url="https://slow.example", name="slow"),
        ]
        with patch("core.fetcher.fetch_source", fake_fetch_source):
            results = asyncio.run(fetch_all(sources, concurrency=2, timeout=1, overall_timeout=1))
        by_name = {r.source.name: r for r in results}
        self.assertEqual(set(by_name), {"fast", "slow"})
        self.assertTrue(by_name["fast"].success)
        self.assertFalse(by_name["slow"].success)
        self.assertEqual(by_name["slow"].error, "overall-timeout")


class TimeoutNotDeadEvidenceTests(unittest.TestCase):
    def test_main_overall_timeout_keeps_previous_consecutive_dead(self):
        import main as m

        source = Source(url="https://slow.example/sub", name="slow")
        timeout_result = FetchResult(source=source, success=False, error="overall-timeout")

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [timeout_result]

        async def fake_geo_flag_map(nodes):
            return {}

        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "stats.json").write_text(
                json.dumps({"source_scores": {"slow": {
                    "consecutive_dead": 1,
                    "url_digest": m.url_digest(source.url),
                }}}),
                encoding="utf-8",
            )
            args = _args(d, real_test=False, global_output=False, all_output_mode="light")
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        self.assertEqual(stats["source_scores"]["slow"]["consecutive_dead"], 1)
        self.assertEqual(stats["source_scores"]["slow"]["recommendation"], "observe")
        self.assertEqual(stats["source_scores"]["slow"]["last_fetch_error"], "overall-timeout")

    def test_audit_overall_timeout_does_not_advance_dead_count(self):
        from tools.audit_sources import audit

        async def timeout_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [FetchResult(source=s, success=False, error="overall-timeout") for s in sources]

        with tempfile.TemporaryDirectory() as d:
            sources_path = Path(d) / "sources.yaml"
            sources_path.write_text(
                yaml.safe_dump(
                    {"sources": [{"url": "https://slow.example/sub", "name": "slow", "kind": "url",
                                 "enabled": True}]},
                    sort_keys=False,
                ),
                encoding="utf-8",
            )
            output = Path(d) / "source_audit.json"
            output.write_text(
                json.dumps({"sources": [
                    {"name": "slow", "url": "https://slow.example/sub", "consecutive_dead": 19}
                ]}),
                encoding="utf-8",
            )
            with patch("tools.audit_sources.fetch_all", timeout_all):
                asyncio.run(audit(str(sources_path), str(output), disable_dead_threshold=20))
            row = json.loads(output.read_text(encoding="utf-8"))["sources"][0]
            config = yaml.safe_load(sources_path.read_text(encoding="utf-8"))
        self.assertEqual(row["consecutive_dead"], 19)
        self.assertTrue(config["sources"][0]["enabled"])


class UnnamedSourceIdentityTests(unittest.TestCase):
    def test_source_identity_uses_digest_for_unnamed_sources(self):
        import main as m

        prefix = "https://example.com/" + "a" * 60
        unnamed_a = Source(url=prefix + "/one?token=secret-a")
        unnamed_b = Source(url=prefix + "/two?token=secret-b")
        identity_a = m.source_identity(unnamed_a)
        identity_b = m.source_identity(unnamed_b)
        self.assertNotEqual(identity_a, identity_b)
        self.assertNotIn("secret", identity_a)
        self.assertNotIn("example.com", identity_a)
        self.assertEqual(m.source_identity(Source(url=unnamed_a.url, name="named")), "named")

    def test_unnamed_sources_with_same_prefix_keep_separate_dead_counts(self):
        import main as m

        prefix = "https://example.com/" + "a" * 60
        source_a = Source(url=prefix + "/one", name="")
        source_b = Source(url=prefix + "/two", name="")
        node = Node("vless", "n", "8.8.4.8", 443, {"uuid": UUID})

        async def fake_geo_flag_map(nodes):
            return {}

        rounds = [
            [FetchResult(source=source_a, success=False, error="timeout"),
             FetchResult(source=source_b, success=True, nodes=[node])],
            [FetchResult(source=source_a, success=True, nodes=[node]),
             FetchResult(source=source_b, success=False, error="timeout")],
        ]
        with tempfile.TemporaryDirectory() as d:
            for results in rounds:
                async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120, _results=results):
                    return _results

                args = _args(d, real_test=False, global_output=False, all_output_mode="light")
                with patch("main.load_sources", return_value=[source_a, source_b]), \
                     patch("main.fetch_all", fake_fetch_all), \
                     patch("main.geo_flag_map", fake_geo_flag_map):
                    asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        scores = stats["source_scores"]
        self.assertEqual(len(scores), 2)
        self.assertTrue(all(v["consecutive_dead"] <= 1 for v in scores.values()))
        self.assertFalse(any(v["recommendation"] == "disable-candidate" for v in scores.values()))


class CleanupApplyUrlBindingTests(unittest.TestCase):
    @staticmethod
    def _disable_rows():
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        stats = {"source_scores": {"src": {"score": 0.0, "recommendation": "disable-candidate", "tested": 0,
                                           "consecutive_dead": 2}}}
        audit = {"sources": [{"name": "src", "url": "https://old.example/sub", "consecutive_dead": 2, "nodes": 0}]}
        return build_cleanup_suggestions(stats, audit)["disable"]

    def test_apply_skips_same_name_replaced_url(self):
        from tools.suggest_source_cleanup import (
            apply_disable_suggestions,
            build_disable_patch_preview,
            select_disable_targets,
        )

        targets = select_disable_targets(self._disable_rows())
        self.assertEqual(targets, {"src": "https://old.example/sub"})
        self.assertEqual(select_disable_targets(self._disable_rows(), only={"other"}), {})
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text(
                yaml.safe_dump({"sources": [
                    {"url": "https://new.example/sub", "name": "src", "kind": "url", "enabled": True}
                ]}, sort_keys=False),
                encoding="utf-8",
            )
            preview = build_disable_patch_preview(str(src), targets)
            changed = apply_disable_suggestions(str(src), targets)
            config = yaml.safe_load(src.read_text(encoding="utf-8"))
        self.assertIn("changed: 0", preview)
        self.assertEqual(changed, 0)
        self.assertTrue(config["sources"][0]["enabled"])

    def test_apply_disables_only_when_url_matches(self):
        from tools.suggest_source_cleanup import apply_disable_suggestions

        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text(
                yaml.safe_dump({"sources": [
                    {"url": "https://old.example/sub", "name": "src", "kind": "url", "enabled": True}
                ]}, sort_keys=False),
                encoding="utf-8",
            )
            changed = apply_disable_suggestions(str(src), {"src": "https://old.example/sub"})
            config = yaml.safe_load(src.read_text(encoding="utf-8"))
        self.assertEqual(changed, 1)
        self.assertFalse(config["sources"][0]["enabled"])


class Round5ReviewFixesTests(unittest.TestCase):
    def test_load_source_dead_counts_requires_matching_url_digest(self):
        from core.stats import load_source_dead_counts

        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "stats.json").write_text(json.dumps({
                "source_scores": {
                    "same": {"consecutive_dead": 3, "url_digest": "old-digest"},
                    "legacy": {"consecutive_dead": 4},
                    "keep": {"consecutive_dead": 5, "url_digest": "cur-digest"},
                },
            }), encoding="utf-8")
            counts = load_source_dead_counts(
                d, {"same": "new-digest", "legacy": "new-digest", "keep": "cur-digest"}
            )
        self.assertEqual(counts, {"keep": 5})

    def test_main_same_name_new_url_starts_dead_count_fresh(self):
        import main as m

        source = Source(url="https://new.example/sub", name="same")
        failing = FetchResult(source=source, success=False, error="timeout")

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [failing]

        async def fake_geo_flag_map(nodes):
            return {}

        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "stats.json").write_text(json.dumps({
                "source_scores": {"same": {
                    "consecutive_dead": 1,
                    "url_digest": m.url_digest("https://old.example/sub"),
                }},
            }), encoding="utf-8")
            args = _args(d, real_test=False, global_output=False, all_output_mode="light")
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        entry = stats["source_scores"]["same"]
        self.assertEqual(entry["consecutive_dead"], 1)
        self.assertEqual(entry["recommendation"], "observe")
        self.assertEqual(entry["url_digest"], m.url_digest(source.url))

    def test_cleanup_excludes_batch_timeout_source_from_disable(self):
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        stats = {"source_scores": {"slow": {
            "score": 0.0, "recommendation": "disable-candidate", "tested": 0,
            "consecutive_dead": 2, "last_fetch_error": "overall-timeout",
        }}}
        audit = {"sources": [{"name": "slow", "url": "https://slow.example/sub", "error": "overall-timeout",
                               "consecutive_dead": 2, "nodes": 0}]}
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual(suggestions["disable"], [])
        row = next(r for r in suggestions["observe"] if r["name"] == "slow")
        self.assertEqual(row["consecutive_dead"], 2)
        self.assertIn("总超时", row["reason"])

    def test_cleanup_uses_audit_timeout_when_stats_lacks_fetch_error(self):
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        stats = {"source_scores": {}}
        audit = {"sources": [{"name": "slow", "url": "https://slow.example/sub", "error": "overall-timeout",
                               "consecutive_dead": 2, "nodes": 0}]}
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual(suggestions["disable"], [])
        self.assertEqual([r["name"] for r in suggestions["observe"]], ["slow"])

    def test_cleanup_still_flags_plain_failure_at_threshold(self):
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        stats = {"source_scores": {"dead": {
            "score": 0.0, "recommendation": "disable-candidate", "tested": 0,
            "consecutive_dead": 2, "last_fetch_error": "timeout",
        }}}
        audit = {"sources": []}
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual([r["name"] for r in suggestions["disable"]], ["dead"])

    def test_audit_timeout_source_at_threshold_stays_enabled(self):
        from tools.audit_sources import audit

        async def timeout_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [FetchResult(source=s, success=False, error="overall-timeout") for s in sources]

        with tempfile.TemporaryDirectory() as d:
            sources_path = Path(d) / "sources.yaml"
            sources_path.write_text(
                yaml.safe_dump(
                    {"sources": [{"url": "https://slow.example/sub", "name": "slow", "kind": "url",
                                 "enabled": True}]},
                    sort_keys=False,
                ),
                encoding="utf-8",
            )
            output = Path(d) / "source_audit.json"
            output.write_text(
                json.dumps({"sources": [
                    {"name": "slow", "url": "https://slow.example/sub", "consecutive_dead": 20}
                ]}),
                encoding="utf-8",
            )
            with patch("tools.audit_sources.fetch_all", timeout_all):
                asyncio.run(audit(str(sources_path), str(output), disable_dead_threshold=20))
            payload = json.loads(output.read_text(encoding="utf-8"))
            config = yaml.safe_load(sources_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["sources"][0]["consecutive_dead"], 20)
        self.assertEqual(payload["auto_disable_candidates"], [])
        self.assertTrue(config["sources"][0]["enabled"])

    def test_write_stats_json_ignores_preexisting_tmp_symlink(self):
        import main as m

        with tempfile.TemporaryDirectory() as d:
            victim = Path(d) / "victim.txt"
            victim.write_text("KEEP", encoding="utf-8")
            (Path(d) / "stats.json.tmp").symlink_to(victim)
            m.write_stats_json(d, {"source_scores": {}})
            self.assertEqual(victim.read_text(encoding="utf-8"), "KEEP")
            self.assertEqual(json.loads((Path(d) / "stats.json").read_text(encoding="utf-8")), {"source_scores": {}})
            self.assertEqual([p.name for p in Path(d).glob(".stats.json.*.tmp")], [])


class Round6ReviewFixesTests(unittest.TestCase):
    def test_pin_ws_empty_host_list_restores_default_host(self):
        from core.tester import pin_node_to

        node = Node("vless", "ws-empty-host", "node.example", 443, {
            "uuid": UUID,
            "tls": {"enabled": True, "server_name": "node.example"},
            "transport": {"type": "ws", "path": "/ws", "headers": {"Host": []}},
        })
        pinned = pin_node_to(node, "93.184.216.34")
        self.assertEqual(pinned.raw["transport"]["headers"]["Host"], "node.example:443")

        blank = Node("vless", "ws-blank-host", "node.example", 443, {
            "uuid": UUID,
            "transport": {"type": "ws", "path": "/ws", "headers": {"host": ["", "  "]}},
        })
        headers = pin_node_to(blank, "93.184.216.34").raw["transport"]["headers"]
        self.assertEqual(headers.get("Host"), "node.example:443")
        self.assertNotIn("host", headers)

        explicit = Node("vless", "ws-list-host", "node.example", 443, {
            "uuid": UUID,
            "transport": {"type": "ws", "path": "/ws", "headers": {"host": ["cdn.example.com"]}},
        })
        headers = pin_node_to(explicit, "93.184.216.34").raw["transport"]["headers"]
        self.assertEqual(headers.get("host"), ["cdn.example.com"])
        self.assertNotIn("Host", headers)

    def test_source_scores_overall_timeout_keeps_count_but_observe(self):
        scores = build_source_scores(
            {"slow": 0}, {}, {"slow": 2},
            source_digests={"slow": "d"},
            source_fetch_errors={"slow": "overall-timeout"},
        )
        self.assertEqual(scores["slow"]["consecutive_dead"], 2)
        self.assertEqual(scores["slow"]["recommendation"], "observe")
        plain = build_source_scores(
            {"dead": 0}, {}, {"dead": 2},
            source_digests={"dead": "d"},
            source_fetch_errors={"dead": "timeout"},
        )
        self.assertEqual(plain["dead"]["recommendation"], "disable-candidate")

    def test_cleanup_ignores_stale_stats_for_same_name_new_url(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        stats = {"source_scores": {"same": {
            "score": 0.0, "recommendation": "disable-candidate", "tested": 0,
            "consecutive_dead": 2, "url_digest": url_digest("https://old.example/sub"),
        }}}
        audit = {"sources": [{
            "name": "same", "url": "https://new.example/sub", "consecutive_dead": 0,
            "nodes": 12, "ok": True, "error": "",
        }]}
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual(suggestions["disable"], [])

    def test_cleanup_keeps_audit_failure_evidence_when_main_timed_out(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        url = "https://same.example/sub"
        stats = {"source_scores": {"same": {
            "score": 0.0, "recommendation": "disable-candidate", "tested": 0,
            "consecutive_dead": 2, "last_fetch_error": "overall-timeout",
            "url_digest": url_digest(url),
        }}}
        audit = {"sources": [{
            "name": "same", "url": url, "consecutive_dead": 3, "nodes": 0,
            "ok": False, "error": "timeout",
        }]}
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual([r["name"] for r in suggestions["disable"]], ["same"])
        self.assertEqual(suggestions["disable"][0]["consecutive_dead"], 3)


class StatsAtomicWriteTests(unittest.TestCase):
    def test_write_stats_json_keeps_previous_file_when_write_fails(self):
        import main as m

        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "stats.json"
            original = '{"source_scores": {"a": {"consecutive_dead": 5}}}'
            path.write_text(original, encoding="utf-8")

            def failing_dump(obj, fp, **kwargs):
                fp.write('{"source_scores": {"a":')
                raise OSError("disk full")

            with patch("main.json.dump", failing_dump):
                with self.assertRaises(OSError):
                    m.write_stats_json(d, {"source_scores": {}})
            self.assertEqual(path.read_text(encoding="utf-8"), original)
            self.assertFalse((Path(d) / "stats.json.tmp").exists())

    def test_write_stats_json_accepts_output_dir_outside_cwd_and_temp(self):
        import main as m

        with tempfile.TemporaryDirectory() as d:
            with patch("core.path_safety._allowed_roots", return_value=(Path("/nonexistent-root"),)):
                m.write_stats_json(d, {"source_scores": {}})
            self.assertEqual(json.loads((Path(d) / "stats.json").read_text(encoding="utf-8")), {"source_scores": {}})


class Round7ReviewFixesTests(unittest.TestCase):
    def test_pin_ws_host_list_drops_empty_leading_items(self):
        from core.tester import pin_node_to

        node = Node("vless", "ws-empty-first-host", "node.example", 443, {
            "uuid": UUID,
            "tls": {"enabled": True, "server_name": "node.example"},
            "transport": {"type": "ws", "path": "/ws", "headers": {"Host": ["", "cdn.example.com"]}},
        })
        headers = pin_node_to(node, "93.184.216.34").raw["transport"]["headers"]
        self.assertEqual(headers.get("Host"), ["cdn.example.com"])

        node2 = Node("vless", "ws-blank-first-host", "node.example", 443, {
            "uuid": UUID,
            "transport": {"type": "ws", "path": "/ws", "headers": {"host": ["  ", "cdn.example.com"]}},
        })
        headers2 = pin_node_to(node2, "93.184.216.34").raw["transport"]["headers"]
        self.assertEqual(headers2.get("host"), ["cdn.example.com"])

    def test_cleanup_url_mismatch_clears_stale_score_fields(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        stats = {"source_scores": {"same": {
            "score": 0.1, "recommendation": "downweight", "tested": 10, "pass_rate": 0.0,
            "parsed_nodes": 50, "consecutive_dead": 0, "url_digest": url_digest("https://old.example/sub"),
        }}}
        audit = {"sources": [{
            "name": "same", "url": "https://new.example/sub", "consecutive_dead": 0,
            "nodes": 12, "ok": True, "error": "",
        }]}
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual(suggestions["downweight"], [])
        row = next(r for r in suggestions["observe"] if r["name"] == "same")
        self.assertEqual(row["score"], 0.0)
        self.assertEqual(row["tested"], 0)
        self.assertIsNone(row["pass_rate"])
        self.assertEqual(row["parsed_nodes"], 12)

    def test_cleanup_stats_only_disable_binds_url_digest(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import (
            apply_disable_suggestions,
            build_cleanup_suggestions,
            select_disable_targets,
        )

        dead_url = "https://dead.example/sub"
        stats = {"source_scores": {"dead": {
            "score": 0.0, "recommendation": "disable-candidate", "tested": 0,
            "consecutive_dead": 2, "last_fetch_error": "timeout", "url_digest": url_digest(dead_url),
        }}}
        rows = build_cleanup_suggestions(stats, {"sources": []})["disable"]
        self.assertEqual([r["name"] for r in rows], ["dead"])
        targets = select_disable_targets(rows)
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text(yaml.safe_dump({"sources": [
                {"url": dead_url, "name": "dead", "kind": "url", "enabled": True}
            ]}, sort_keys=False), encoding="utf-8")
            self.assertEqual(apply_disable_suggestions(str(src), targets), 1)
            config = yaml.safe_load(src.read_text(encoding="utf-8"))
        self.assertFalse(config["sources"][0]["enabled"])

        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text(yaml.safe_dump({"sources": [
                {"url": "https://changed.example/sub", "name": "dead", "kind": "url", "enabled": True}
            ]}, sort_keys=False), encoding="utf-8")
            self.assertEqual(apply_disable_suggestions(str(src), targets), 0)
            config = yaml.safe_load(src.read_text(encoding="utf-8"))
        self.assertTrue(config["sources"][0]["enabled"])

    def test_cleanup_newer_audit_success_overrides_older_stats_dead_count(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        url = "https://same.example/sub"
        stats = {
            "timestamp": "2026-12-18 05:00:00",
            "source_scores": {"same": {
                "score": 0.0, "recommendation": "disable-candidate", "tested": 0,
                "consecutive_dead": 2, "last_fetch_error": "timeout", "url_digest": url_digest(url),
            }},
        }
        audit = {
            "generated_at_utc": "2026-12-18 06:00:00",
            "sources": [{
                "name": "same", "url": url, "consecutive_dead": 0, "nodes": 12,
                "ok": True, "error": "",
            }],
        }
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual(suggestions["disable"], [])
        row = next(r for r in suggestions["observe"] if r["name"] == "same")
        self.assertEqual(row["consecutive_dead"], 0)

    def test_main_audit_success_breaks_previous_failure_chain(self):
        import main as m

        url = "https://same.example/sub"
        source = Source(url=url, name="same")
        failing = FetchResult(source=source, success=False, error="timeout")

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [failing]

        async def fake_geo_flag_map(nodes):
            return {}

        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "stats.json").write_text(json.dumps({
                "timestamp": "2026-12-18 05:00:00",
                "source_scores": {"same": {
                    "consecutive_dead": 1, "url_digest": m.url_digest(url),
                }},
            }), encoding="utf-8")
            (Path(d) / "source_audit.json").write_text(json.dumps({
                "generated_at_utc": "2026-12-18 06:00:00",
                "sources": [{
                    "name": "same", "url": url, "consecutive_dead": 0, "nodes": 12,
                    "ok": True, "error": "",
                }],
            }), encoding="utf-8")
            args = _args(d, real_test=False, global_output=False, all_output_mode="light")
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        entry = stats["source_scores"]["same"]
        self.assertEqual(entry["consecutive_dead"], 1)
        self.assertEqual(entry["recommendation"], "observe")

    def test_audit_payload_records_utc_generated_at(self):
        from tools.audit_sources import audit

        async def ok_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [FetchResult(source=s, success=True, nodes=[]) for s in sources]

        with tempfile.TemporaryDirectory() as d:
            sources_path = Path(d) / "sources.yaml"
            sources_path.write_text(yaml.safe_dump(
                {"sources": [{"url": "https://ok.example/sub", "name": "ok", "kind": "url", "enabled": True}]},
                sort_keys=False,
            ), encoding="utf-8")
            output = Path(d) / "source_audit.json"
            with patch("tools.audit_sources.fetch_all", ok_all):
                asyncio.run(audit(str(sources_path), str(output)))
            payload = json.loads(output.read_text(encoding="utf-8"))
        self.assertRegex(payload["generated_at_utc"], r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$")

    def test_unique_tag_shares_suffix_progress_for_shared_clamped_prefix(self):
        from core.generator import _unique_clamped_tag

        used: set[str] = set()
        next_seq: dict[str, int] = {}
        prefix46 = "x" * 46
        name_a = prefix46 + "AA"
        name_b = prefix46 + "BB"
        _unique_clamped_tag(name_a, used, next_seq)
        _unique_clamped_tag(name_b, used, next_seq)
        tag_a2 = _unique_clamped_tag(name_a, used, next_seq)
        tag_b2 = _unique_clamped_tag(name_b, used, next_seq)
        self.assertEqual(len(next_seq), 1)
        self.assertTrue(tag_a2.endswith("#1"))
        self.assertTrue(tag_b2.endswith("#2"))


class Round8ReviewFixesTests(unittest.TestCase):
    def test_cleanup_newer_stats_ignores_stale_url_mismatch_audit(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import (
            apply_disable_suggestions,
            build_cleanup_suggestions,
            select_disable_targets,
        )

        url_a = "https://old.example/sub"
        url_b = "https://new.example/sub"
        stats = {"timestamp": "2020-01-01 06:00:00", "source_scores": {"same": {
            "score": 0.0, "recommendation": "disable-candidate", "tested": 0,
            "consecutive_dead": 2, "last_fetch_error": "timeout",
            "url_digest": url_digest(url_b),
        }}}
        audit = {"generated_at_utc": "2020-01-01 05:00:00", "sources": [{
            "name": "same", "url": url_a, "consecutive_dead": 0,
            "nodes": 12, "ok": True, "error": "",
        }]}
        suggestions = build_cleanup_suggestions(stats, audit, disable_dead_threshold=2)
        self.assertEqual([r["name"] for r in suggestions["disable"]], ["same"])
        row = suggestions["disable"][0]
        self.assertEqual(row["url"], "")
        self.assertEqual(row["url_digest"], url_digest(url_b))
        targets = select_disable_targets(suggestions["disable"])
        self.assertEqual(targets, {"same": "digest:" + url_digest(url_b)})
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text(yaml.safe_dump({"sources": [
                {"url": url_b, "name": "same", "kind": "url", "enabled": True}
            ]}, sort_keys=False), encoding="utf-8")
            self.assertEqual(apply_disable_suggestions(str(src), targets), 1)
            config = yaml.safe_load(src.read_text(encoding="utf-8"))
        self.assertFalse(config["sources"][0]["enabled"])

    def test_cleanup_newer_audit_still_isolates_old_stats_on_url_change(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        stats = {"timestamp": "2020-01-01 05:00:00", "source_scores": {"same": {
            "score": 0.0, "recommendation": "disable-candidate", "tested": 0,
            "consecutive_dead": 2, "last_fetch_error": "timeout",
            "url_digest": url_digest("https://old.example/sub"),
        }}}
        audit = {"generated_at_utc": "2020-01-01 06:00:00", "sources": [{
            "name": "same", "url": "https://new.example/sub", "consecutive_dead": 0,
            "nodes": 12, "ok": True, "error": "",
        }]}
        suggestions = build_cleanup_suggestions(stats, audit, disable_dead_threshold=2)
        self.assertEqual(suggestions["disable"], [])
        row = next(r for r in suggestions["observe"] if r["name"] == "same")
        self.assertEqual(row["consecutive_dead"], 0)
        self.assertEqual(row["parsed_nodes"], 12)

    def test_audit_resets_previous_chain_after_main_success(self):
        from core.stats import url_digest
        from tools.audit_sources import audit
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        url = "https://same2.example/sub"

        async def fail_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [FetchResult(source=s, success=False, error="timeout") for s in sources]

        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text(yaml.safe_dump({"sources": [
                {"url": url, "name": "same2", "kind": "url", "enabled": True}
            ]}, sort_keys=False), encoding="utf-8")
            out = Path(d) / "source_audit.json"
            out.write_text(json.dumps({
                "generated_at_utc": "2020-01-01 04:00:00",
                "sources": [{"name": "same2", "url": url, "consecutive_dead": 3,
                             "nodes": 0, "ok": False, "error": "timeout"}],
            }), encoding="utf-8")
            stats = {"timestamp": "2020-01-01 05:00:00", "source_scores": {"same2": {
                "score": 0.5, "recommendation": "prefer", "tested": 3,
                "consecutive_dead": 0, "last_fetch_error": "",
                "url_digest": url_digest(url), "last_observed_at": "2020-01-01 05:00:00",
            }}}
            (Path(d) / "stats.json").write_text(json.dumps(stats), encoding="utf-8")
            with patch("tools.audit_sources.fetch_all", fail_all):
                asyncio.run(audit(str(src), str(out)))
            payload = json.loads(out.read_text(encoding="utf-8"))
            row = payload["sources"][0]
            suggestions = build_cleanup_suggestions(stats, payload, disable_dead_threshold=2)
        self.assertEqual(row["consecutive_dead"], 1)
        self.assertEqual(suggestions["disable"], [])

    def test_audit_resets_previous_chain_with_legacy_stats_timestamp(self):
        from core.stats import url_digest
        from tools.audit_sources import audit

        url = "https://same5.example/sub"

        async def fail_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [FetchResult(source=s, success=False, error="timeout") for s in sources]

        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text(yaml.safe_dump({"sources": [
                {"url": url, "name": "same5", "kind": "url", "enabled": True}
            ]}, sort_keys=False), encoding="utf-8")
            out = Path(d) / "source_audit.json"
            out.write_text(json.dumps({
                "generated_at_utc": "2020-01-01 04:00:00",
                "sources": [{"name": "same5", "url": url, "consecutive_dead": 3,
                             "nodes": 0, "ok": False, "error": "timeout"}],
            }), encoding="utf-8")
            (Path(d) / "stats.json").write_text(json.dumps({
                "timestamp": "2020-01-01 05:00:00",
                "source_scores": {"same5": {
                    "consecutive_dead": 0, "last_fetch_error": "", "url_digest": url_digest(url),
                }},
            }), encoding="utf-8")
            with patch("tools.audit_sources.fetch_all", fail_all):
                asyncio.run(audit(str(src), str(out)))
            payload = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual(payload["sources"][0]["consecutive_dead"], 1)

    def test_cleanup_timeout_keeps_main_success_zero_over_old_audit(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        url = "https://same4.example/sub"
        for observed in ("", "2020-01-01 05:00:00"):
            with self.subTest(observed=observed):
                score = {
                    "score": 0.5, "recommendation": "observe", "tested": 3,
                    "consecutive_dead": 0, "last_fetch_error": "overall-timeout",
                    "url_digest": url_digest(url),
                }
                if observed:
                    score["last_observed_at"] = observed
                stats = {"timestamp": "2020-01-01 06:00:00", "source_scores": {"same4": score}}
                audit = {"generated_at_utc": "2020-01-01 04:00:00", "sources": [{
                    "name": "same4", "url": url, "consecutive_dead": 3,
                    "nodes": 0, "ok": False, "error": "timeout",
                }]}
                suggestions = build_cleanup_suggestions(stats, audit, disable_dead_threshold=2)
                self.assertEqual(suggestions["disable"], [])
                row = next(r for r in suggestions["observe"] if r["name"] == "same4")
                self.assertEqual(row["consecutive_dead"], 0)
                self.assertIn("总超时", row["reason"])

    def test_cleanup_timeout_ignores_stale_audit_after_main_failure(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        url = "https://same3.example/sub"
        stats = {"timestamp": "2020-01-01 06:00:00", "source_scores": {"same3": {
            "score": 0.5, "recommendation": "observe", "tested": 3,
            "consecutive_dead": 1, "last_fetch_error": "overall-timeout",
            "url_digest": url_digest(url), "last_observed_at": "2020-01-01 05:30:00",
        }}}
        audit = {"generated_at_utc": "2020-01-01 04:00:00", "sources": [{
            "name": "same3", "url": url, "consecutive_dead": 2,
            "nodes": 0, "ok": False, "error": "timeout",
        }]}
        suggestions = build_cleanup_suggestions(stats, audit, disable_dead_threshold=2)
        self.assertEqual(suggestions["disable"], [])
        row = next(r for r in suggestions["observe"] if r["name"] == "same3")
        self.assertEqual(row["consecutive_dead"], 1)
        self.assertIn("总超时", row["reason"])

    def test_cleanup_timeout_adopts_audit_newer_than_main_observation(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        url = "https://same6.example/sub"
        stats = {"timestamp": "2020-01-01 06:00:00", "source_scores": {"same6": {
            "score": 0.0, "recommendation": "observe", "tested": 0,
            "consecutive_dead": 2, "last_fetch_error": "overall-timeout",
            "url_digest": url_digest(url), "last_observed_at": "2020-01-01 04:00:00",
        }}}
        audit = {"generated_at_utc": "2020-01-01 05:00:00", "sources": [{
            "name": "same6", "url": url, "consecutive_dead": 3,
            "nodes": 0, "ok": False, "error": "timeout",
        }]}
        suggestions = build_cleanup_suggestions(stats, audit, disable_dead_threshold=2)
        self.assertEqual([r["name"] for r in suggestions["disable"]], ["same6"])
        self.assertEqual(suggestions["disable"][0]["consecutive_dead"], 3)

    def test_main_records_observed_at_and_retains_on_timeout(self):
        import main as m

        url = "https://same.example/sub"
        source = Source(url=url, name="same")

        async def timeout_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [FetchResult(source=source, success=False, error="overall-timeout")]

        async def fake_geo_flag_map(nodes):
            return {}

        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "stats.json").write_text(json.dumps({
                "timestamp": "2020-01-01 04:00:00",
                "source_scores": {"same": {
                    "consecutive_dead": 0, "url_digest": m.url_digest(url),
                    "last_observed_at": "2020-01-01 04:00:00",
                }},
            }), encoding="utf-8")
            args = _args(d, real_test=False, global_output=False, all_output_mode="light")
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", timeout_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        entry = stats["source_scores"]["same"]
        self.assertEqual(entry["consecutive_dead"], 0)
        self.assertEqual(entry["last_observed_at"], "2020-01-01 04:00:00")

    def test_main_updates_observed_at_on_decisive_failure(self):
        import main as m

        url = "https://same7.example/sub"
        source = Source(url=url, name="same7")

        async def fail_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [FetchResult(source=source, success=False, error="timeout")]

        async def fake_geo_flag_map(nodes):
            return {}

        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "stats.json").write_text(json.dumps({
                "timestamp": "2020-01-01 04:00:00",
                "source_scores": {"same7": {
                    "consecutive_dead": 0, "url_digest": m.url_digest(url),
                    "last_observed_at": "2020-01-01 04:00:00",
                }},
            }), encoding="utf-8")
            args = _args(d, real_test=False, global_output=False, all_output_mode="light")
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fail_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        entry = stats["source_scores"]["same7"]
        self.assertEqual(entry["consecutive_dead"], 1)
        self.assertNotEqual(entry["last_observed_at"], "2020-01-01 04:00:00")
        self.assertRegex(entry["last_observed_at"], r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$")

    def test_validate_config_rejects_derived_identity_name_collision(self):
        from core.stats import derived_source_identity
        from tools.validate_config import validate_sources

        url = "https://unnamed.example/sub"
        with tempfile.TemporaryDirectory() as d:
            cfg = Path(d) / "sources.yaml"
            cfg.write_text(yaml.safe_dump({"sources": [
                {"url": url, "kind": "url", "enabled": True},
                {"url": "https://healthy.example/sub", "name": derived_source_identity(url),
                 "kind": "url", "enabled": True},
            ]}, sort_keys=False), encoding="utf-8")
            errors = validate_sources(str(cfg))
            self.assertTrue(any("派生标识冲突" in e for e in errors))
            cfg.write_text(yaml.safe_dump({"sources": [
                {"url": url, "kind": "url", "enabled": True},
                {"url": "https://healthy.example/sub", "name": "healthy",
                 "kind": "url", "enabled": True},
            ]}, sort_keys=False), encoding="utf-8")
            self.assertEqual(validate_sources(str(cfg)), [])

    def test_main_rejects_source_identity_collision(self):
        import main as m

        s1 = Source(url="https://unnamed.example/sub", name="")
        s2 = Source(url="https://healthy.example/sub", name=m.source_identity(s1))
        with tempfile.TemporaryDirectory() as d:
            args = _args(d, real_test=False, global_output=False, all_output_mode="light")
            with patch("main.load_sources", return_value=[s1, s2]), self.assertRaises(ValueError):
                asyncio.run(m.run(args))


class Round9ReviewFixesTests(unittest.TestCase):
    def test_cleanup_newer_audit_timeout_uses_audit_count_and_observe(self):
        from core.stats import url_digest
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        url = "https://same4.example/sub"
        stats = {"timestamp": "2020-01-01 06:00:00", "source_scores": {"same4": {
            "score": 0.5, "recommendation": "observe", "tested": 3,
            "consecutive_dead": 2, "last_fetch_error": "timeout",
            "url_digest": url_digest(url), "last_observed_at": "2020-01-01 05:30:00",
        }}}
        audit = {"generated_at_utc": "2020-01-01 06:30:00", "sources": [{
            "name": "same4", "url": url, "consecutive_dead": 0,
            "nodes": 0, "ok": False, "error": "overall-timeout",
        }]}
        suggestions = build_cleanup_suggestions(stats, audit, disable_dead_threshold=2)
        self.assertEqual(suggestions["disable"], [])
        row = next(r for r in suggestions["observe"] if r["name"] == "same4")
        self.assertEqual(row["consecutive_dead"], 0)
        self.assertIn("总超时", row["reason"])

    def test_audit_main_failures_do_not_raise_autodisable_baseline(self):
        from core.stats import url_digest
        from tools.audit_sources import audit

        url = "https://main-only.example/sub"

        async def fail_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [FetchResult(source=s, success=False, error="timeout") for s in sources]

        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text(yaml.safe_dump({"sources": [
                {"url": url, "name": "sameE", "kind": "url", "enabled": True}
            ]}, sort_keys=False), encoding="utf-8")
            out = Path(d) / "source_audit.json"
            out.write_text(json.dumps({
                "generated_at_utc": "2020-01-01 04:00:00",
                "sources": [{"name": "sameE", "url": url, "consecutive_dead": 0,
                             "nodes": 12, "ok": True, "error": ""}],
            }), encoding="utf-8")
            (Path(d) / "stats.json").write_text(json.dumps({
                "timestamp": "2020-01-01 06:00:00",
                "source_scores": {"sameE": {
                    "consecutive_dead": 19, "last_observed_at": "2020-01-01 06:00:00",
                    "last_fetch_error": "timeout", "url_digest": url_digest(url),
                }},
            }), encoding="utf-8")
            with patch("tools.audit_sources.fetch_all", fail_all):
                asyncio.run(audit(str(src), str(out), disable_dead_threshold=20))
            payload = json.loads(out.read_text(encoding="utf-8"))
            config = yaml.safe_load(src.read_text(encoding="utf-8"))
        self.assertEqual(payload["sources"][0]["consecutive_dead"], 1)
        self.assertTrue(config["sources"][0].get("enabled", True))

    def test_cleanup_nameless_source_disable_binding(self):
        from core.stats import derived_source_identity, url_digest
        from tools.suggest_source_cleanup import (
            apply_disable_suggestions,
            build_cleanup_suggestions,
            build_disable_patch_preview,
            select_disable_targets,
        )

        url = "https://unnamed-dead.example/sub"
        key = derived_source_identity(url)
        stats = {"timestamp": "2020-01-01 06:00:00", "source_scores": {key: {
            "score": 0.0, "recommendation": "disable-candidate", "tested": 0,
            "consecutive_dead": 2, "last_fetch_error": "timeout",
            "url_digest": url_digest(url),
        }}}
        rows = build_cleanup_suggestions(stats, {"sources": []}, disable_dead_threshold=2)["disable"]
        self.assertEqual([r["name"] for r in rows], [key])
        targets = select_disable_targets(rows)
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text(yaml.safe_dump({"sources": [
                {"url": url, "kind": "url", "enabled": True}
            ]}, sort_keys=False), encoding="utf-8")
            preview = yaml.safe_load(build_disable_patch_preview(str(src), targets))
            self.assertEqual(preview["changed"], 1)
            self.assertEqual(apply_disable_suggestions(str(src), targets), 1)
            config = yaml.safe_load(src.read_text(encoding="utf-8"))
        self.assertFalse(config["sources"][0]["enabled"])

        # URL 已更换时摘要绑定不能命中
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text(yaml.safe_dump({"sources": [
                {"url": "https://changed.example/sub", "kind": "url", "enabled": True}
            ]}, sort_keys=False), encoding="utf-8")
            self.assertEqual(apply_disable_suggestions(str(src), targets), 0)
            config = yaml.safe_load(src.read_text(encoding="utf-8"))
        self.assertTrue(config["sources"][0]["enabled"])

    def test_main_plaintext_dropped_counts_unique_nodes(self):
        import main as m

        plain = Node("http", "plain-only", "93.184.216.40", 8080, {})
        source = Source(url="https://plain.example/sub", name="plain-src")
        fetched = FetchResult(source=source, success=True, nodes=[plain])

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [fetched]

        async def fake_geo_flag_map(nodes):
            return {}

        class FakeTester:
            def __init__(self, *args, **kwargs):
                pass

            async def test_all(self, nodes):
                return [TestResult(node=n, success=True, latency_ms=50, jitter_ms=0, speed_kbps=100)
                        for n in nodes]

        with tempfile.TemporaryDirectory() as d:
            args = _args(d, real_test=True, global_output=True, all_output_mode="light")
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map), \
                 patch("core.tester.SingBoxTester", FakeTester):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        self.assertEqual(stats["nodes_plaintext_dropped"], 1)


class Round10ReviewFixesTests(unittest.TestCase):
    def test_global_reserved_tag_renamed(self):
        nodes = [Node("vless", "GLOBAL", "93.184.216.34", 443, {"uuid": UUID}),
                 Node("vless", "oknode", "93.184.216.35", 443, {"uuid": UUID})]
        tags = [n.tag for n in _prepare_nodes(nodes)]
        self.assertNotIn("GLOBAL", tags)
        self.assertEqual(len(tags), len(set(tags)))

    def test_same_ip_equivalent_ipv6_literals(self):
        from core.filtering import same_ip

        self.assertTrue(same_ip("2001:4860:4860:0:0:0:0:8888", "2001:4860:4860::8888"))
        self.assertTrue(same_ip("93.184.216.34", "93.184.216.34"))
        self.assertFalse(same_ip("node.example", "93.184.216.34"))

    def test_plain_grpc_ipv6_literal_not_rejected(self):
        from core.tester import SingBoxTester

        node = parse_content(
            "vless://00000000-0000-0000-0000-000000000002@[2001:4860:4860:0:0:0:0:8888]:8080"
            "?encryption=none&type=grpc&serviceName=svc#v6-grpc-plain"
        )[0]
        captured: list[Node] = []

        def fake_build(candidate, port):
            captured.append(candidate)
            return None

        tester = SingBoxTester(sb_path=__file__,
                               verified_ips={node.fingerprint(): "2001:4860:4860::8888"})
        with patch("core.tester.build_singbox_config", fake_build):
            res = asyncio.run(tester.test_one(node))
        self.assertEqual(len(captured), 1)
        self.assertNotEqual(res.error, "ssrf:unpinned-no-tls-grpc")

    def test_discover_keeps_expanded_ipv6_literal(self):
        from tools.discover_new_sources import _verify_public_nodes

        node = parse_content(
            "vless://00000000-0000-0000-0000-000000000003@[2001:4860:4860:0:0:0:0:8888]:443"
            "?encryption=none&type=grpc&serviceName=svc#v6-disc"
        )[0]

        async def resolver(host, port, timeout):
            return ["2001:4860:4860::8888"]

        verified, dropped = asyncio.run(_verify_public_nodes([node], 10, resolver=resolver))
        self.assertEqual(len(verified), 1)
        self.assertEqual(dropped, 0)

    def test_cleanup_unnamed_audit_success_clears_disable(self):
        from core.stats import derived_source_identity, url_digest
        from tools.suggest_source_cleanup import build_cleanup_suggestions

        url = "https://unnamed-recovered.example/sub"
        key = derived_source_identity(url)
        stats = {"timestamp": "2020-01-01 06:00:00", "source_scores": {key: {
            "score": 0.0, "recommendation": "disable-candidate", "tested": 0,
            "consecutive_dead": 2, "last_observed_at": "2020-01-01 05:00:00",
            "url_digest": url_digest(url),
        }}}
        for audit_name in (None, ""):
            audit = {"generated_at_utc": "2020-01-01 06:30:00", "sources": [{
                "name": audit_name, "url": url, "ok": True, "nodes": 15,
                "consecutive_dead": 0, "error": "",
            }]}
            suggestions = build_cleanup_suggestions(stats, audit, disable_dead_threshold=2)
            self.assertEqual(suggestions["disable"], [])
            row = next(r for r in suggestions["observe"] if r["name"] == key)
            self.assertEqual(row["consecutive_dead"], 0)

    def test_validate_config_null_name_counts_as_unnamed(self):
        from core.stats import derived_source_identity
        from tools.validate_config import validate_sources

        url_a = "https://a-null-name.example/sub"
        url_b = "https://b-derived-name.example/sub"
        with tempfile.TemporaryDirectory() as d:
            cfg = Path(d) / "sources.yaml"
            cfg.write_text(yaml.safe_dump({"sources": [
                {"url": url_a, "name": None, "kind": "url", "enabled": True},
                {"url": url_b, "name": derived_source_identity(url_a), "kind": "url", "enabled": True},
            ]}, sort_keys=False), encoding="utf-8")
            errs = validate_sources(str(cfg))
        self.assertTrue(any("冲突" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
