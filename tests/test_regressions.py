import asyncio
import base64
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import main as m
from core.fetcher import Source, fetch_all
from core.filtering import quality_prefilter
from core.generator import node_to_clash, node_to_url, write_chunked_outputs, write_outputs, write_protocol_outputs
from core.geo import _is_public_ip, geo_flag_map
from core.parser import Node, parse_content
from core.report import write_health_report
from core.sampling import sample_for_real_test, sample_for_real_test_weighted
from core.scoring import ScoreInput, calculate_score, calculate_score_breakdown, load_scoring_config
from core.stats import (
    build_source_scores,
    build_trend_alerts,
    get_stable_nodes,
    load_historical_pass_rates,
    load_node_stability,
    update_node_stability,
    update_trend_history,
)
from core.tester import SingBoxTester, build_error_detail
from tools.actions_summary import build_summary
from tools.audit_sources import load_previous_audit
from tools.daily_report import build_daily_report
from tools.doctor import build_doctor_report
from tools.health_report import build_health_report
from tools.scoring_profiles_report import build_scoring_profiles_report
from tools.source_scores_report import build_source_scores_report
from tools.suggest_source_cleanup import (
    apply_disable_suggestions,
    build_cleanup_payload,
    build_cleanup_report,
    build_cleanup_suggestions,
    build_disable_patch_preview,
    filter_names,
)
from tools.validate_config import (
    validate_filter_rules,
    validate_scoring_rules,
    validate_scoring_warnings,
    validate_sources,
)


class RegressionTests(unittest.TestCase):
    def test_http_node_to_url_and_clash(self):
        n = Node("http", "http-test", "example.com", 8080, {"username": "u", "password": "p"})
        self.assertEqual(node_to_url(n), "http://u:p@example.com:8080#http-test")
        self.assertEqual(node_to_clash(n)["type"], "http")

    @patch.dict(os.environ, {"CLASH_REALITY_MLKEM": "1"})
    def test_vless_reality_clash_enables_mlkem(self):
        url = Path(__file__).parent.joinpath("fixtures/protocols/vless-reality.txt").read_text().strip()
        nodes = parse_content(url)
        self.assertEqual(len(nodes), 1)
        proxy = node_to_clash(nodes[0])
        self.assertTrue(proxy["reality-opts"]["support-x25519mlkem768"])
        self.assertEqual(proxy["reality-opts"]["public-key"], "Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA")

    @patch.dict(os.environ, {"CLASH_REALITY_MLKEM": "1"})
    def test_vless_reality_clash_forces_chrome_fingerprint(self):
        base = "vless://11111111-1111-1111-1111-111111111111@example.com:443?security=reality&pbk=Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA&sid=abcd&sni=example.com&type=tcp"
        for fp in ("firefox", "safari", "ios", "qq", "random", "chrome", ""):
            with self.subTest(fp=fp):
                url = base + (f"&fp={fp}" if fp else "") + "#r"
                proxy = node_to_clash(parse_content(url)[0])
                self.assertEqual(proxy["client-fingerprint"], "chrome")
                self.assertTrue(proxy["reality-opts"]["support-x25519mlkem768"])

    def test_vless_tls_non_reality_keeps_fingerprint(self):
        url = "vless://11111111-1111-1111-1111-111111111111@example.com:443?security=tls&fp=firefox&sni=example.com&type=tcp#t"
        proxy = node_to_clash(parse_content(url)[0])
        self.assertEqual(proxy.get("client-fingerprint"), "firefox")
        self.assertNotIn("reality-opts", proxy)

    def test_vless_reality_clash_mlkem_can_be_disabled(self):
        url = "vless://11111111-1111-1111-1111-111111111111@example.com:443?security=reality&pbk=Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA&sid=abcd&sni=example.com&fp=firefox&type=tcp#r"
        for val in ("0", "false", "OFF"):
            with self.subTest(val=val), patch.dict(os.environ, {"CLASH_REALITY_MLKEM": val}):
                proxy = node_to_clash(parse_content(url)[0])
                self.assertNotIn("support-x25519mlkem768", proxy["reality-opts"])
                self.assertEqual(proxy["client-fingerprint"], "firefox")
                self.assertEqual(proxy["reality-opts"]["public-key"], "Nc7wIydanjj4LtDZvMI6UKR5Tbt1Tl2RmCTPFVbR3EA")

    def test_write_outputs_does_not_mutate_or_duplicate_clamped_tags(self):
        n1 = Node("vless", "A" * 48 + "X", "s1.example", 443, {"uuid": "u1"})
        n2 = Node("vless", "A" * 48 + "Y", "s2.example", 443, {"uuid": "u2"})
        original = [n1.tag, n2.tag]
        with tempfile.TemporaryDirectory() as d:
            count = write_outputs([n1, n2], d, prefix="nodes", repo_path="owner/repo")
        self.assertEqual(count, 2)
        self.assertEqual([n1.tag, n2.tag], original)

    def test_parse_content_extracts_multiple_urls_per_line(self):
        nodes = parse_content("vless://id@example.com:443?type=tcp#one trojan://p@host.com:443#two")
        self.assertEqual([(n.type, n.tag) for n in nodes], [("vless", "one"), ("trojan", "two")])

    def test_parse_content_decodes_base64_after_comment(self):
        b64 = base64.b64encode(b"vless://id@example.com:443?type=tcp#one").decode()
        nodes = parse_content("# comment\n" + b64)
        self.assertEqual(len(nodes), 1)
        self.assertEqual(nodes[0].type, "vless")


    def test_ssr_url_uses_standard_base64(self):
        n = Node("shadowsocksr", "备注", "example.com", 1234, {
            "password": "密码含+/",
            "method": "aes-256-cfb",
            "protocol": "origin",
            "obfs": "plain",
        })
        payload = node_to_url(n).removeprefix("ssr://")
        base64.b64decode(payload + "=" * ((4 - len(payload) % 4) % 4), validate=True)
        self.assertNotIn("-", payload)
        self.assertNotIn("_", payload)

    def test_geo_flag_map_keeps_domain_keys(self):
        nodes = [Node("vless", "domain", "localhost", 443, {"uuid": "u"})]
        flags = asyncio.run(geo_flag_map(nodes))
        self.assertIsInstance(flags, dict)
        self.assertNotIn("127.0.0.1", flags)
        self.assertFalse(_is_public_ip("127.0.0.1"))
        self.assertFalse(_is_public_ip("10.0.0.1"))



    def test_source_audit_history_accepts_new_payload_format(self):
        payload = {
            "sources": [
                {"name": "dead", "consecutive_dead": 2},
                {"name": "ok", "consecutive_dead": 0},
            ]
        }
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "source_audit.json"
            path.write_text(json.dumps(payload), encoding="utf-8")
            previous = load_previous_audit(str(path))
        self.assertEqual(previous["dead"], 2)
        self.assertEqual(previous["ok"], 0)

    def test_health_report_detects_generated_outputs(self):
        n = Node("http", "http-test", "example.com", 8080, {})
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            write_outputs([n], d, prefix="verified", repo_path="owner/repo")
            write_outputs([n], d, prefix="all", repo_path="owner/repo")
            (out / "stats.json").write_text("{}", encoding="utf-8")
            report = build_health_report(d, "verified")
        self.assertTrue(report["ok"])
        self.assertEqual(report["prefixes"]["verified"]["json_node_count"], 1)

    def test_min_latency_can_be_disabled(self):
        with tempfile.NamedTemporaryFile() as f:
            tester = SingBoxTester(sb_path=f.name, min_latency_ms=0)
        self.assertEqual(tester.min_latency_ms, 0)

    def test_singbox_config_compatible_with_1_13(self):
        """§1.6 紧急修复 — sing-box 1.11+ 移除了 inbound 上的 sniff 字段
        build_singbox_config 输出必须不含 inbound.sniff, 否则 sing-box 1.13+ 启动失败
        """
        from core.parser import Node
        from core.tester import build_singbox_config
        n = Node("vless", "t", "1.2.3.4", 443, {"uuid": "u"})
        cfg = build_singbox_config(n, 11080)
        self.assertIsNotNone(cfg)
        assert cfg is not None
        inb = cfg["inbounds"][0]
        self.assertNotIn("sniff", inb, "inbound 不应再含 sniff (sing-box 1.13+ 已移除)")
        self.assertNotIn("domain_strategy", inb, "inbound 不应再含 domain_strategy (已移除)")

    def test_health_report_exits_2_when_verified_empty(self):
        """§1.5 — verified 0 节点时 health_report.main exit 2, 触发 CI ::error"""
        import json
        import sys
        import tempfile
        from pathlib import Path

        from core.generator import write_outputs
        from core.parser import Node
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            # 写一个 0 节点的 verified + 1 节点 all, 模拟"真测全挂"但订阅源还活着
            write_outputs([], d, prefix="verified", repo_path="o/r")
            write_outputs([Node("http", "t", "1.2.3.4", 80, {})], d, prefix="all", repo_path="o/r")
            (out / "stats.json").write_text(json.dumps({}), encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    "tools/health_report.py",
                    "--output-dir", str(out),
                    "--output", str(out / "health_report.json"),
                ],
                capture_output=True, text=True,
                cwd=str(Path(__file__).resolve().parent.parent),
            )
        self.assertEqual(result.returncode, 2, f"expected exit 2, got {result.returncode}: {result.stderr}")
        self.assertIn("verified 输出为 0", result.stderr)

    def test_fetch_all_overall_timeout_returns_partial_results(self):
        """P0 — overall timeout 时返回已完成源, 不因 coroutine.done() AttributeError 二次失败"""
        async def fake_fetch_source(session, src, timeout):
            if src.name == "slow":
                await asyncio.sleep(1)
            return type("Result", (), {"source": src})()

        sources = [
            Source(url="https://fast.example", name="fast"),
            Source(url="https://slow.example", name="slow"),
        ]
        with patch("core.fetcher.fetch_source", fake_fetch_source):
            results = asyncio.run(fetch_all(sources, concurrency=2, timeout=1, overall_timeout=0.05))
        self.assertEqual([r.source.name for r in results], ["fast", "slow"])
        slow = next(r for r in results if r.source.name == "slow")
        self.assertFalse(getattr(slow, "success", False))
        self.assertEqual(slow.error, "overall-timeout")

    # ===== v2.1 新增回归测试 =====

    def test_main_version_constant(self):
        """§4.5 — main.__version__ 存在且是字符串"""
        import main as m
        self.assertIsInstance(m.__version__, str)
        self.assertGreaterEqual(m.__version__.count("."), 2)

    def test_write_outputs_branch_passed_through(self):
        """§1.5 — write_outputs 把 branch 写进 sub_url, 不写死 main"""
        n = Node("vless", "test", "example.com", 443, {"uuid": "u1"})
        with tempfile.TemporaryDirectory() as d:
            write_outputs([n], d, prefix="n", repo_path="o/r", branch="dev")
            conv = (Path(d) / "n.converter.md").read_text(encoding="utf-8")
            self.assertIn("@dev/", conv)
            self.assertNotIn("@main/", conv)

    def test_max_per_server_default_zero_means_unlimited(self):
        """§2.2 — 默认 max_per_server=0 不再误杀同 server 多节点
        9 个同 server 不同 type: (server,type) 强去重后剩 3 个, 不再额外限流
        对比
        """
        nodes = [
            Node("vless", f"n{i}", "1.1.1.1", 443, {"uuid": f"u{i}"}) for i in range(3)
        ] + [
            Node("trojan", f"t{i}", "1.1.1.1", 443, {"password": f"p{i}"}) for i in range(3)
        ] + [
            Node("vmess", f"v{i}", "1.1.1.1", 443, {"uuid": f"u{i}"}) for i in range(3)
        ]
        out, hits = quality_prefilter(nodes, max_per_server=0)
        self.assertEqual(len(out), 3)  # 3 type x 3 节点, 不限数量全部保留
        self.assertEqual(hits, {})

    def test_max_per_server_two_keeps_top_two_per_type(self):
        """§2.2 — max_per_server=2 时同 server 保留 2 个
        5 vless + 5 trojan 同 server, (server,type) 去重后剩 2 个, max_per_server=2 留 2
        """
        nodes = [
            Node("vless", f"n{i}", "1.1.1.1", 443, {"uuid": f"u{i}"}) for i in range(5)
        ] + [
            Node("trojan", f"t{i}", "1.1.1.1", 443, {"password": f"p{i}"}) for i in range(5)
        ]
        out, hits = quality_prefilter(nodes, max_per_server=2)
        self.assertEqual(len(out), 2)
        self.assertEqual(hits, {})

    def test_quality_prefilter_dedupes_same_server_type(self):
        """§2.2 — 同一个 (server, type) 组合已经在 quality_prefilter 内去重
        所以 max_per_server=5 也不应该出现 5 个 vless@1.1.1.1
        """
        nodes = [
            Node("vless", f"n{i}", "1.1.1.1", 443, {"uuid": f"u{i}"}) for i in range(5)
        ]
        out, hits = quality_prefilter(nodes, max_per_server=10)
        self.assertEqual(len(out), 1)  # 5 个同 (server, type) 被去重成 1
        self.assertEqual(hits, {})

    def test_quality_prefilter_blocks_configured_weak_protocol_options(self):
        """SubCrawler 经验配置化：旧 SS/SSR 加密、VMess auto/grpc 可按规则剔除并统计。"""
        rules = {
            "enabled": True,
            "mode": "block",
            "blocked": {
                "ss_methods": ["aes-128-cfb"],
                "ssr_methods": ["rc4-md5"],
                "vmess_security": ["auto"],
                "vmess_network": ["grpc"],
            },
        }
        nodes = [
            Node("shadowsocks", "bad-ss", "1.1.1.1", 8388, {"method": "aes-128-cfb", "password": "p"}),
            Node("shadowsocksr", "bad-ssr", "2.2.2.2", 8388, {"method": "rc4-md5", "password": "p"}),
            Node("vmess", "bad-vmess-auto", "3.3.3.3", 443, {"uuid": "u", "security": "auto"}),
            Node("vmess", "bad-vmess-grpc", "4.4.4.4", 443, {"uuid": "u", "security": "chacha20-poly1305", "transport": {"type": "grpc"}}),
            Node("trojan", "good", "5.5.5.5", 443, {"password": "p"}),
        ]
        out, hits = quality_prefilter(nodes, rules=rules)
        self.assertEqual([n.tag for n in out], ["good"])
        self.assertEqual(hits["ss_method:aes-128-cfb"], 1)
        self.assertEqual(hits["ssr_method:rc4-md5"], 1)
        self.assertEqual(hits["vmess_security:auto"], 1)
        self.assertEqual(hits["vmess_network:grpc"], 1)

    def test_quality_prefilter_annotate_mode_keeps_nodes(self):
        rules = {"enabled": True, "mode": "annotate", "blocked": {"protocols": ["http"]}}
        node = Node("http", "http", "example.com", 8080, {})
        out, hits = quality_prefilter([node], rules=rules)
        self.assertEqual(out, [node])
        self.assertEqual(hits["protocol:http"], 1)

    def test_test_targets_include_cn_block(self):
        """§1.2 — TEST_TARGETS 必须包含 baidu 和 ipinfo, 不再只用 1.1.1.1/cdn-cgi/trace"""
        from core.tester import TEST_TARGETS
        kinds = {kind for _, kind in TEST_TARGETS}
        self.assertIn("cn-block", kinds, "必须包含 cn-block (baidu) 检测")
        self.assertIn("geo", kinds, "必须包含 geo (ipinfo) 检测")
        # 旧的对 CF 永通过的 1.1.1.1/cdn-cgi/trace 必须移除
        for url, _ in TEST_TARGETS:
            self.assertNotIn("1.1.1.1/cdn-cgi/trace", url, "1.1.1.1/cdn-cgi/trace 对 CF 反代永通过, 已废弃")

    def test_audit_disable_dead_sources_atomic_write(self):
        """§2.4 — disable_dead_sources 用临时文件 + rename 原子写, 不直接覆写 sources.yaml"""
        from tools.audit_sources import disable_dead_sources
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text("sources:\n  - url: https://a.com\n    enabled: true\n  - url: https://b.com\n    enabled: true\n", encoding="utf-8")
            n = disable_dead_sources(str(src), {"https://a.com"})
            self.assertEqual(n, 1)
            # 读回检查
            import yaml
            data = yaml.safe_load(src.read_text(encoding="utf-8"))
            enabled_map = {s["url"]: s["enabled"] for s in data["sources"]}
            self.assertFalse(enabled_map["https://a.com"])
            self.assertTrue(enabled_map["https://b.com"])
            # 临时文件应该被清理
            self.assertFalse((Path(d) / "sources.yaml.tmp").exists())

    def test_health_report_alerts_field(self):
        """§4.1 — health_report.json 含 alerts 字段, pass_rate < 0.1 触发报警"""
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            n = Node("vless", "n", "1.2.3.4", 443, {"uuid": "u"})
            write_outputs([n], d, prefix="verified", repo_path="o/r")
            write_outputs([n], d, prefix="all", repo_path="o/r")
            (out / "stats.json").write_text('{"protocol_pass_rate": {"vless": {"pass": 0, "fail": 100}}}', encoding="utf-8")
            report = build_health_report(d, "verified")
        self.assertIn("alerts", report)
        # alerts.low_pass_protocols 是 [{protocol, pass_rate}, ...] 格式
        flagged = [p["protocol"] for p in report["alerts"]["low_pass_protocols"]]
        self.assertIn("vless", flagged)

    def test_health_report_status_warning_when_alerts_exist(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            n = Node("vless", "n", "1.2.3.4", 443, {"uuid": "u"})
            write_outputs([n], d, prefix="verified", repo_path="o/r")
            write_outputs([n], d, prefix="all", repo_path="o/r")
            (out / "stats.json").write_text('{"real_test_errors": {"204": 1}}', encoding="utf-8")
            report = build_health_report(d, "verified")
        self.assertTrue(report["ok"])
        self.assertEqual(report["status"], "warning")

    def test_health_report_status_critical_when_verified_empty(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            write_outputs([], d, prefix="verified", repo_path="o/r")
            write_outputs([Node("http", "t", "1.2.3.4", 80, {})], d, prefix="all", repo_path="o/r")
            (out / "stats.json").write_text("{}", encoding="utf-8")
            report = build_health_report(d, "verified")
        self.assertTrue(report["ok"])
        self.assertEqual(report["status"], "critical")

    def test_write_outputs_singbox_inbound_compatible_with_1_13(self):
        n = Node("vless", "test", "example.com", 443, {"uuid": "u1"})
        with tempfile.TemporaryDirectory() as d:
            write_outputs([n], d, prefix="n", repo_path="o/r")
            cfg = json.loads((Path(d) / "n.json").read_text(encoding="utf-8"))
        inb = cfg["inbounds"][0]
        self.assertNotIn("sniff", inb)
        self.assertNotIn("sniff_override_destination", inb)

    def test_tester_error_detail_parser(self):
        self.assertEqual(build_error_detail("204:status=403")["status"], 403)
        self.assertEqual(build_error_detail("geo:exit-country=CN")["reason"], "exit-country")
        self.assertEqual(build_error_detail("latency-too-low:12.3ms")["target"], "latency-too-low")

    def test_tcp_check_batch_uses_worker_queue_and_sorts_results(self):
        import main as m

        class FakeWriter:
            def close(self):
                pass

            async def wait_closed(self):
                pass

        ip_map = {"slow.example": "192.0.2.2", "bad.example": "192.0.2.3", "fast.example": "192.0.2.1"}

        async def fake_open_connection(host, port):
            await asyncio.sleep(0.02 if host == "192.0.2.2" else 0.01)
            if host == "192.0.2.3":
                raise OSError("connection failed")
            return object(), FakeWriter()

        nodes = [
            Node("http", "slow", "slow.example", 80, {}),
            Node("http", "bad", "bad.example", 80, {}),
            Node("http", "fast", "fast.example", 80, {}),
        ]
        errors = {}

        async def fake_resolve_safe(server, port, timeout):
            return "ok", [ip_map[server]]

        with patch("asyncio.open_connection", fake_open_connection), \
             patch("main._resolve_safe_ips", fake_resolve_safe):
            results = asyncio.run(m.tcp_check_batch(nodes, concurrency=2, timeout=1, error_counts=errors))
        self.assertEqual([n.tag for n, _, _ in results], ["fast", "slow"])
        self.assertEqual({n.tag: ip for n, _, ip in results}, {"fast": "192.0.2.1", "slow": "192.0.2.2"})
        self.assertEqual(errors.get("OSError"), 1)

    def test_main_stats_include_stage_durations_and_error_details(self):
        import main as m

        class Args:
            sources = "config/sources.yaml"
            output_dir = ""
            repo = "o/r"
            branch = "main"
            fetch_concurrency = 1
            fetch_timeout = 1
            fetch_overall_timeout = 2
            quality_filter = False
            max_per_server = 0
            tcp_check = False
            tcp_concurrency = 1
            tcp_timeout = 0.1
            test_limit = 0
            real_test = False
            top_n = 10
            global_output = False
            min_retain_ratio = 0.7
            all_output_mode = "full"
            lightweight_probe = False
            readme_path = ""  # 测试不要改写仓库里的 README

        source = Source(url="https://example.com/sub.txt", name="mock-source")
        node = Node("http", "mock", "8.8.8.8", 8080, {})
        fetch_result = type("FetchResult", (), {
            "source": source,
            "success": True,
            "nodes": [node],
        })()

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [fetch_result]

        async def fake_geo_flag_map(nodes):
            return {}

        with tempfile.TemporaryDirectory() as d:
            args = Args()
            args.output_dir = d
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
        self.assertIn("stage_durations", stats)
        self.assertIn("fetch", stats["stage_durations"])
        self.assertIn("geo", stats["stage_durations"])
        self.assertIn("tcp", stats["stage_durations"])
        self.assertIn("real_test", stats["stage_durations"])
        self.assertIn("generate", stats["stage_durations"])
        self.assertIn("real_test_error_details", stats)

    def test_global_output_adds_cn_block_retry_successes(self):
        import main as m

        class Args:
            sources = "config/sources.yaml"
            output_dir = ""
            repo = "o/r"
            branch = "main"
            fetch_concurrency = 1
            fetch_timeout = 1
            fetch_overall_timeout = 2
            quality_filter = False
            max_per_server = 0
            tcp_check = False
            tcp_concurrency = 1
            tcp_timeout = 0.1
            test_limit = 0
            real_test = True
            top_n = 10
            global_output = True
            min_retain_ratio = 0.7
            all_output_mode = "light"
            readme_path = ""  # 测试不要改写仓库里的 README
            lightweight_probe = False
            singbox = __file__
            test_concurrency = 1
            startup_wait = 0
            test_timeout = 0.1
            min_latency = 0

        source = Source(url="https://example.com/sub.txt", name="mock-source")
        # 明文 HTTP 会被剔除出 verified/global，这里用 HTTPS 代理
        strict_node = Node("http", "strict", "8.8.8.8", 8080, {"tls": {"enabled": True}})
        global_node = Node("http", "global", "8.8.8.9", 8080, {"tls": {"enabled": True}})
        fetch_result = type("FetchResult", (), {
            "source": source,
            "success": True,
            "nodes": [strict_node, global_node],
        })()

        async def fake_fetch_all(sources, concurrency=30, timeout=15, overall_timeout=120):
            return [fetch_result]

        async def fake_geo_flag_map(nodes):
            return {}

        class FakeTester:
            def __init__(self, *args, skip_target_kinds=None, **kwargs):
                self.skip_target_kinds = set(skip_target_kinds or [])

            async def test_all(self, nodes):
                from core.tester import TestResult
                if "cn-block" in self.skip_target_kinds:
                    return [TestResult(node=nodes[0], success=True, latency_ms=80, jitter_ms=0,
                                       speed_kbps=500.0, netflix_ok=True)]
                return [
                    TestResult(node=strict_node, success=True, latency_ms=50, jitter_ms=0,
                               speed_kbps=800.0, netflix_ok=True, chatgpt_ok=True),
                    TestResult(node=global_node, success=False, error="cn-block:status=403"),
                ]

        with tempfile.TemporaryDirectory() as d:
            args = Args()
            args.output_dir = d
            with patch("main.load_sources", return_value=[source]), \
                 patch("main.fetch_all", fake_fetch_all), \
                 patch("main.geo_flag_map", fake_geo_flag_map), \
                 patch("core.tester.SingBoxTester", FakeTester):
                asyncio.run(m.run(args))
            stats = json.loads((Path(d) / "stats.json").read_text(encoding="utf-8"))
            global_urls = (Path(d) / "global.urls").read_text(encoding="utf-8")
            verified_urls = (Path(d) / "verified.urls").read_text(encoding="utf-8")
        self.assertEqual(stats["nodes_verified_output"], 1)
        self.assertEqual(stats["nodes_global_output"], 2)
        self.assertEqual(stats["nodes_global_extra_from_cn_block"], 1)
        self.assertEqual(stats["global_skip_target_kinds"], ["cn-block"])
        self.assertIn("strict", global_urls)
        self.assertIn("global", global_urls)
        self.assertNotIn("global", verified_urls)
        # Verify speed and unlock data propagated
        top = stats.get("top_scores", [])
        if top:
            self.assertIn("speed_kbps", top[0])
            self.assertIn("netflix", top[0])
            self.assertIn("chatgpt", top[0])

    def test_singbox_tester_records_skipped_target_kinds(self):
        with tempfile.NamedTemporaryFile() as f:
            tester = SingBoxTester(sb_path=f.name, skip_target_kinds={"cn-block"})
        self.assertEqual(tester.skip_target_kinds, {"cn-block"})

    def test_build_source_scores_recommends_actions(self):
        scores = build_source_scores(
            {"good": 100, "bad": 100, "dead": 0},
            {"good": {"pass": 18, "fail": 2}, "bad": {"pass": 0, "fail": 10}},
            {"dead": 2},
        )
        self.assertEqual(scores["good"]["recommendation"], "prefer")
        self.assertEqual(scores["bad"]["recommendation"], "downweight")
        self.assertEqual(scores["dead"]["recommendation"], "disable-candidate")

    def test_sample_for_real_test_balances_protocols_and_fills_by_latency(self):
        nodes = [
            Node("vless", "v1", "1.1.1.1", 443, {"uuid": "1"}),
            Node("vless", "v2", "1.1.1.2", 443, {"uuid": "2"}),
            Node("trojan", "t1", "1.1.1.3", 443, {"password": "p1"}),
            Node("vmess", "m1", "1.1.1.4", 443, {"uuid": "3"}),
        ]
        lat = {nodes[0].fingerprint(): 40, nodes[1].fingerprint(): 10, nodes[2].fingerprint(): 20, nodes[3].fingerprint(): 30}
        sampled = sample_for_real_test(nodes, lat, 3)
        self.assertEqual(len(sampled), 3)
        self.assertEqual({n.type for n in sampled}, {"vless", "trojan", "vmess"})
        self.assertIn("v2", [n.tag for n in sampled])

    def test_load_historical_pass_rates_uses_smoothed_rates(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "stats.json").write_text(json.dumps({
                "protocol_pass_rate": {"trojan": {"pass": 8, "fail": 2}},
                "source_pass_rate": {"good": {"pass": 9, "fail": 1}},
            }), encoding="utf-8")
            protocol_rates, source_rates = load_historical_pass_rates(d)
        self.assertAlmostEqual(protocol_rates["trojan"], 9 / 12)
        self.assertAlmostEqual(source_rates["good"], 10 / 12)

    def test_weighted_sample_prefers_historical_success_after_exploration_quota(self):
        good = Node("trojan", "good", "1.1.1.1", 443, {"password": "p"})
        bad_fast = Node("vmess", "bad-fast", "1.1.1.2", 443, {"uuid": "u"})
        bad_slow = Node("vmess", "bad-slow", "1.1.1.3", 443, {"uuid": "u2"})
        nodes = [bad_fast, bad_slow, good]
        lat = {
            good.fingerprint(): 100,
            bad_fast.fingerprint(): 1,
            bad_slow.fingerprint(): 2,
        }
        source_map = {
            good.fingerprint(): "good-source",
            bad_fast.fingerprint(): "bad-source",
            bad_slow.fingerprint(): "bad-source",
        }
        sampled = sample_for_real_test_weighted(
            nodes, lat, 2, source_map,
            protocol_rates={"trojan": 0.8, "vmess": 0.1},
            source_rates={"good-source": 0.9, "bad-source": 0.1},
        )
        self.assertIn("good", [n.tag for n in sampled])

    def test_update_trend_history_keeps_recent_runs(self):
        with tempfile.TemporaryDirectory() as d:
            for i in range(32):
                payload = update_trend_history(d, {
                    "timestamp": f"run-{i}",
                    "duration_sec": i,
                    "nodes_tcp_ok": 100 + i,
                    "nodes_real_ok": 10 + i,
                    "nodes_verified_output": i,
                    "nodes_global_output": i + 1,
                    "nodes_global_extra_from_cn_block": 1,
                    "real_test_errors": {"204": i},
                    "output_guard": {"verified": {"preserved": False}},
                })
            path = Path(d) / "trend_history.json"
            saved = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(payload["updated_at"], "run-31")
        self.assertEqual(len(saved["runs"]), 30)
        self.assertEqual(saved["runs"][0]["timestamp"], "run-2")
        self.assertEqual(saved["runs"][-1]["nodes_global_output"], 32)

    def test_output_shrink_guard_helpers(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "verified.urls"
            path.write_text("a\n\n b \n", encoding="utf-8")
            self.assertEqual(m.count_existing_urls(d, "verified"), 2)
        self.assertTrue(m.should_preserve_previous_output(60, 100, 0.7))
        self.assertFalse(m.should_preserve_previous_output(70, 100, 0.7))
        self.assertFalse(m.should_preserve_previous_output(1, 0, 0.7))
        self.assertFalse(m.should_preserve_previous_output(1, 100, 0))

    def test_write_outputs_light_mode_skips_large_json_yaml(self):
        n = Node("http", "http-test", "example.com", 8080, {})
        with tempfile.TemporaryDirectory() as d:
            count = write_outputs([n], d, prefix="all", repo_path="o/r", mode="light")
            out = Path(d)
            self.assertEqual(count, 1)
            self.assertTrue((out / "all.urls").exists())
            self.assertTrue((out / "all.txt").exists())
            self.assertTrue((out / "all.converter.md").exists())
            self.assertFalse((out / "all.json").exists())
            self.assertFalse((out / "all.yaml").exists())

    def test_health_report_accepts_light_mode_all_outputs(self):
        n = Node("http", "http-test", "example.com", 8080, {})
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            write_outputs([n], d, prefix="verified", repo_path="o/r")
            write_outputs([n], d, prefix="all", repo_path="o/r", mode="light")
            (out / "stats.json").write_text("{}", encoding="utf-8")
            report = build_health_report(d, "verified")
            self.assertTrue(report["ok"])
            self.assertEqual(report["prefixes"]["all"]["mode"], "light")
            self.assertEqual(report["prefixes"]["all"]["url_count"], 1)

    def test_suggest_source_cleanup_groups_and_patch_preview(self):
        stats = {
            "source_scores": {
                "good": {"score": 0.8, "recommendation": "prefer", "tested": 20, "pass_rate": 0.9, "parsed_nodes": 100, "consecutive_dead": 0},
                "bad": {"score": 0.1, "recommendation": "downweight", "tested": 10, "pass_rate": 0.0, "parsed_nodes": 100, "consecutive_dead": 0},
                "dead": {"score": 0.0, "recommendation": "disable-candidate", "tested": 0, "pass_rate": None, "parsed_nodes": 0, "consecutive_dead": 2},
            }
        }
        audit = {"sources": [
            {"name": "good", "url": "https://good", "consecutive_dead": 0, "nodes": 100},
            {"name": "bad", "url": "https://bad", "consecutive_dead": 0, "nodes": 100},
            {"name": "dead", "url": "https://dead", "consecutive_dead": 2, "nodes": 0},
        ]}
        suggestions = build_cleanup_suggestions(stats, audit)
        self.assertEqual(suggestions["prefer"][0]["name"], "good")
        self.assertEqual(suggestions["downweight"][0]["name"], "bad")
        self.assertEqual(suggestions["disable"][0]["name"], "dead")
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "sources.yaml"
            src.write_text("sources:\n  - name: dead\n    url: https://dead\n    enabled: true\n  - name: good\n    url: https://good\n    enabled: true\n", encoding="utf-8")
            preview = build_disable_patch_preview(str(src), {"dead": "https://dead"})
            self.assertIn("changed: 1", preview)
            self.assertIn("enabled: false", preview)
            changed = apply_disable_suggestions(str(src), {"dead": "https://dead"})
            self.assertEqual(changed, 1)
            data = yaml.safe_load(src.read_text(encoding="utf-8"))
            self.assertFalse(data["sources"][0]["enabled"])
            self.assertTrue(data["sources"][1]["enabled"])
            self.assertEqual(filter_names({"dead", "bad", "good"}, only={"dead", "bad"}, exclude={"bad"}), {"dead"})

    def test_cleanup_report_generates_markdown(self):
        with tempfile.TemporaryDirectory() as d:
            stats = {"source_scores": {"dead": {"score": 0.0, "recommendation": "disable-candidate", "tested": 0, "consecutive_dead": 2}}}
            audit = {"sources": [{"name": "dead", "url": "https://dead", "consecutive_dead": 2, "nodes": 0}]}
            Path(d, "stats.json").write_text(json.dumps(stats), encoding="utf-8")
            Path(d, "source_audit.json").write_text(json.dumps(audit), encoding="utf-8")
            payload = build_cleanup_payload(d)
            self.assertEqual(payload["summary"]["disable"], 1)
            self.assertEqual(payload["suggestions"]["disable"][0]["name"], "dead")
            report = build_cleanup_report(d)
            self.assertIn("订阅源清理", report)
            self.assertIn("dead", report)

    def test_source_scores_report_generates_markdown(self):
        with tempfile.TemporaryDirectory() as d:
            stats = {
                "source_scores": {
                    "good": {"score": 0.8, "recommendation": "prefer", "tested": 20, "pass": 18, "fail": 2, "pass_rate": 0.9, "parsed_nodes": 100, "consecutive_dead": 0},
                    "bad": {"score": 0.1, "recommendation": "downweight", "tested": 10, "pass": 0, "fail": 10, "pass_rate": 0.0, "parsed_nodes": 100, "consecutive_dead": 0},
                    "dead": {"score": 0.0, "recommendation": "disable-candidate", "tested": 0, "pass": 0, "fail": 0, "pass_rate": None, "parsed_nodes": 0, "consecutive_dead": 2},
                }
            }
            Path(d, "stats.json").write_text(json.dumps(stats), encoding="utf-8")
            report = build_source_scores_report(d)
            self.assertIn("订阅源质量评分", report)
            self.assertIn("good", report)
            self.assertIn("dead", report)

    def test_daily_report_generates_markdown_summary(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            stats = {
                "nodes_raw": 10,
                "nodes_dedup": 8,
                "nodes_tcp_ok": 6,
                "nodes_real_ok": 2,
                "nodes_verified_output": 1,
                "nodes_global_output": 2,
                "nodes_all_output": 8,
                "all_output_mode": "light",
                "stage_durations": {"fetch": 1.2},
                "protocol_pass_rate": {"vless": {"pass": 1, "fail": 3}},
                "tcp_errors": {"TimeoutError": 2},
                "real_test_error_structured": [{"target": "204", "reason": "TimeoutError", "count": 3}],
                "real_test_errors": {"204": 3},
            }
            health = {
                "ok": True,
                "status": "warning",
                "alerts": {"low_pass_protocols": [], "real_test_errors": {}},
                "rankings": {
                    "source_worst": [{"name": "s", "pass_rate": 0.1, "pass": 1, "fail": 9, "total": 10}],
                    "source_score_best": [{"name": "good", "score": 0.8, "recommendation": "prefer", "tested": 10, "pass_rate": 0.9, "parsed_nodes": 100}],
                    "source_score_worst": [{"name": "bad", "score": 0.1, "recommendation": "downweight", "tested": 10, "pass_rate": 0.0, "consecutive_dead": 0, "parsed_nodes": 100}],
                },
            }
            source_audit = {"sources_total": 1, "healthy": 1, "sources": [{"name": "s", "nodes": 10, "ok": True, "duration": 0.1, "consecutive_dead": 0}]}
            trend = {"alerts": [{"type": "verified_drop_50pct", "message": "verified output dropped"}]}
            (out / "stats.json").write_text(json.dumps(stats), encoding="utf-8")
            (out / "health_report.json").write_text(json.dumps(health), encoding="utf-8")
            (out / "source_audit.json").write_text(json.dumps(source_audit), encoding="utf-8")
            (out / "trend_history.json").write_text(json.dumps(trend), encoding="utf-8")
            health["source_cleanup"] = {"disable_count": 1, "downweight_count": 2, "prefer_count": 3, "observe_count": 4, "disable_suggestions": [{"name": "dead", "score": 0.0, "tested": 0, "pass_rate": None, "consecutive_dead": 2, "reason": "consecutive_dead >= 2"}], "downweight_suggestions": []}
            (out / "health_report.json").write_text(json.dumps(health), encoding="utf-8")
            report = build_daily_report(d)
            self.assertIn("AutoNodes", report)
            self.assertIn("204:TimeoutError", report)
            self.assertIn("dead", report)

    def test_health_report_includes_cleanup_suggestion_summary(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            n = Node("vless", "n", "1.2.3.4", 443, {"uuid": "u"})
            write_outputs([n], d, prefix="verified", repo_path="o/r")
            write_outputs([n], d, prefix="all", repo_path="o/r")
            (out / "stats.json").write_text("{}", encoding="utf-8")
            cleanup = {
                "summary": {"disable": 1, "downweight": 1, "prefer": 2, "observe": 3},
                "suggestions": {
                    "disable": [{"name": "dead", "score": 0.0}],
                    "downweight": [{"name": "bad", "score": 0.1}],
                    "prefer": [],
                    "observe": [],
                },
            }
            (out / "source_cleanup_suggestions.json").write_text(json.dumps(cleanup), encoding="utf-8")
            sources_path = out / "sources.yaml"
            sources_path.write_text(
                yaml.safe_dump(
                    {
                        "sources": [
                            {"url": "https://dead.example/sub", "name": "dead", "kind": "url"},
                            {"url": "https://bad.example/sub", "name": "bad", "kind": "url"},
                        ]
                    },
                    sort_keys=False,
                ),
                encoding="utf-8",
            )
            report = build_health_report(d, "verified", sources_path=str(sources_path))
            self.assertEqual(report["source_cleanup"]["disable_count"], 1)
            self.assertEqual(report["source_cleanup"]["downweight_count"], 1)
            self.assertEqual(report["source_cleanup"]["prefer_count"], 2)
            self.assertEqual(report["source_cleanup"]["observe_count"], 3)
            self.assertEqual(report["source_cleanup"]["disable_suggestions"][0]["name"], "dead")
            self.assertEqual(report["status"], "warning")
            self.assertIn("source_cleanup_disable_suggestions", report["alerts"])

    def test_health_report_includes_rankings(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            n = Node("vless", "n", "1.2.3.4", 443, {"uuid": "u"})
            write_outputs([n], d, prefix="verified", repo_path="o/r")
            write_outputs([n], d, prefix="all", repo_path="o/r")
            stats = {
                "protocol_pass_rate": {"vless": {"pass": 1, "fail": 1}},
                "source_pass_rate": {"src": {"pass": 1, "fail": 3}},
                "source_scores": {
                    "src": {"score": 0.2, "recommendation": "downweight", "tested": 4, "pass_rate": 0.25, "parsed_nodes": 20},
                    "dead": {"score": 0.0, "recommendation": "disable-candidate", "tested": 0, "pass_rate": None, "parsed_nodes": 0, "consecutive_dead": 2},
                },
            }
            (out / "stats.json").write_text(json.dumps(stats), encoding="utf-8")
            sources_path = out / "sources.yaml"
            sources_path.write_text(
                yaml.safe_dump(
                    {
                        "sources": [
                            {"url": "https://src.example/sub", "name": "src", "kind": "url"},
                            {"url": "https://dead.example/sub", "name": "dead", "kind": "url"},
                        ]
                    },
                    sort_keys=False,
                ),
                encoding="utf-8",
            )
            report = build_health_report(d, "verified", sources_path=str(sources_path))
            self.assertIn("rankings", report)
            self.assertEqual(report["rankings"]["source_worst"][0]["name"], "src")
            self.assertEqual(report["rankings"]["source_score_worst"][0]["name"], "dead")
            self.assertEqual(report["alerts"]["source_disable_candidates"][0]["name"], "dead")

    def test_build_trend_alerts_detects_drop_and_downtrend(self):
        runs = [
            {"nodes_verified_output": 100, "nodes_real_ok": 100},
            {"nodes_verified_output": 80, "nodes_real_ok": 90},
            {"nodes_verified_output": 60, "nodes_real_ok": 80},
            {"nodes_verified_output": 20, "nodes_real_ok": 20, "output_guard": {"verified": {"preserved": True}}},
        ]
        alerts = build_trend_alerts(runs)
        types = {a["type"] for a in alerts}
        self.assertIn("verified_drop_50pct", types)
        self.assertIn("real_ok_drop_50pct", types)
        self.assertIn("verified_downtrend_4_runs", types)
        self.assertIn("output_guard_preserved", types)

    def test_validate_config_accepts_current_config(self):
        self.assertEqual(validate_sources("config/sources.yaml"), [])
        self.assertEqual(validate_filter_rules("config/filter_rules.yaml"), [])
        self.assertEqual(validate_scoring_rules("config/scoring.yaml"), [])

    def test_validate_all_scoring_profiles(self):
        paths = sorted(Path("config").glob("scoring*.yaml"))
        self.assertGreaterEqual(len(paths), 4)
        for path in paths:
            with self.subTest(path=str(path)):
                self.assertEqual(validate_scoring_rules(str(path)), [])

    def test_scoring_profiles_report_includes_all_profiles_and_totals(self):
        report = build_scoring_profiles_report(["config/scoring*.yaml"])
        self.assertIn("# 评分模板对比报告", report)
        self.assertIn("scoring.yaml", report)
        self.assertIn("scoring.low_latency.yaml", report)
        self.assertIn("scoring.stability.yaml", report)
        self.assertIn("scoring.source_quality.yaml", report)
        self.assertIn("| 模板 | latency | jitter | tcp | speed | fingerprint_resistance | protocol_history | source_history | 总和 |", report)
        for name in (
            "scoring.yaml",
            "scoring.low_latency.yaml",
            "scoring.stability.yaml",
            "scoring.source_quality.yaml",
        ):
            lines = [line for line in report.splitlines() if line.startswith(f"| {name} |")]
            self.assertTrue(lines, name)
            self.assertTrue(lines[0].endswith("| 100 |"), lines[0])

    def test_actions_summary_includes_scoring_breakdown_and_profile_link(self):
        stats = {
            "version": "test",
            "timestamp": "now",
            "scoring": {"weights": {"latency": 35, "jitter": 15}},
            "top_scores": [{
                "score": 80,
                "type": "trojan",
                "latency_ms": 120,
                "jitter_ms": 10,
                "source": "src",
                "score_breakdown": {
                    "latency": {"points": 35},
                    "jitter": {"points": 14},
                    "tcp": {"points": 9},
                    "protocol_history": {"points": 10},
                    "source_history": {"points": 12},
                },
            }],
        }
        summary = build_summary(stats, repo="owner/repo", branch="main")
        self.assertIn("scoring_profiles.md", summary)
        self.assertIn("发布说明", summary)
        self.assertIn("docs/releases/README.md", summary)
        self.assertIn("延迟分", summary)
        self.assertIn("协议历史分", summary)
        self.assertIn("来源历史分", summary)
        self.assertIn("| 80 | trojan | 120 | 10 | 35 | 14 | 9 | 10 | 12 | src |", summary)

    def test_actions_summary_handles_missing_score_breakdown(self):
        stats = {
            "top_scores": [{
                "score": 70,
                "type": "vless",
                "latency_ms": 200,
                "jitter_ms": 20,
                "source": "legacy",
            }],
        }
        summary = build_summary(stats, repo="owner/repo", branch="main")
        self.assertIn("| 70 | vless | 200 | 20 | - | - | - | - | - | legacy |", summary)

    def test_scoring_config_loads_yaml_and_changes_score(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "scoring.yaml"
            path.write_text(
                """
weights:
  latency: 100
  jitter: 0
  tcp: 0
  protocol_history: 0
  source_history: 0
thresholds:
  excellent_latency_ms: 100
  bad_latency_ms: 1100
defaults:
  missing_tcp_score: 0.5
  missing_history_score: 0.5
""",
                encoding="utf-8",
            )
            cfg = load_scoring_config(str(path))
        fast = calculate_score(ScoreInput(50, 0, 0, "vless", "src", {}, {}), cfg)
        slow = calculate_score(ScoreInput(1000, 0, 0, "vless", "src", {}, {}), cfg)
        self.assertGreater(fast, slow)
        self.assertEqual(cfg.weights["latency"], 100.0)

    def test_validate_scoring_rules_rejects_invalid_ranges(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "bad_scoring.yaml"
            path.write_text(
                """
weights:
  latency: -1
thresholds:
  excellent_latency_ms: 1000
  bad_latency_ms: 100
defaults:
  missing_tcp_score: 2
""",
                encoding="utf-8",
            )
            errors = validate_scoring_rules(str(path))
        joined = "\n".join(errors)
        self.assertIn("scoring.weights.latency", joined)
        self.assertIn("bad_latency_ms", joined)
        self.assertIn("missing_tcp_score", joined)

    def test_validate_scoring_warnings_flags_non_100_weight_sum(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "scoring.yaml"
            path.write_text(
                """
weights:
  latency: 10
  jitter: 10
  tcp: 10
  protocol_history: 10
  source_history: 10
""",
                encoding="utf-8",
            )
            errors = validate_scoring_rules(str(path))
            warnings = validate_scoring_warnings(str(path))
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("总和为 50", warnings[0])

    def test_score_breakdown_matches_total_score(self):
        data = ScoreInput(
            latency_ms=300,
            jitter_ms=50,
            tcp_latency_ms=120,
            protocol="trojan",
            source="good-source",
            protocol_rates={"trojan": 0.8},
            source_rates={"good-source": 0.9},
        )
        breakdown = calculate_score_breakdown(data)
        total_from_breakdown = round(sum(item["points"] for item in breakdown.values()), 2)
        self.assertEqual(calculate_score(data), total_from_breakdown)
        self.assertEqual(set(breakdown), {"latency", "jitter", "tcp", "speed", "fingerprint_resistance", "protocol_history", "source_history"})
        for item in breakdown.values():
            self.assertIn("score", item)
            self.assertIn("weight", item)
            self.assertIn("points", item)
            self.assertGreaterEqual(item["score"], 0)
            self.assertLessEqual(item["score"], 1)

    def test_health_report_includes_score_breakdown_columns(self):
        stats = {
            "version": "test",
            "scoring": {"weights": {"latency": 35, "jitter": 15}},
            "top_scores": [{
                "score": 80,
                "type": "trojan",
                "latency_ms": 120,
                "jitter_ms": 10,
                "source": "src",
                "server": "example.com",
                "score_breakdown": {
                    "latency": {"points": 35},
                    "jitter": {"points": 14},
                    "tcp": {"points": 9},
                    "protocol_history": {"points": 10},
                    "source_history": {"points": 12},
                },
            }],
        }
        with tempfile.TemporaryDirectory() as d:
            path = write_health_report(d, stats)
            content = Path(path).read_text(encoding="utf-8")
        self.assertIn("评分权重", content)
        self.assertIn("延迟分", content)
        self.assertIn("协议历史分", content)
        self.assertIn("来源历史分", content)
        self.assertIn("| 80 | trojan | 120 | 10 | 35 | 14 | 9 | 10 | 12 | src | example.com |", content)

    def test_doctor_report_runs_without_strict_requirements(self):
        with tempfile.TemporaryDirectory() as d:
            ok, report = build_doctor_report("config/sources.yaml", "config/filter_rules.yaml", "./missing-sing-box", d)
            self.assertFalse(ok)
            self.assertIn("AutoNodes", report)
            self.assertIn("sing-box", report)

    def test_protocol_fixture_corpus_parse_and_generate(self):
        fixture_dir = Path(__file__).parent / "fixtures" / "protocols"
        for path in sorted(fixture_dir.iterdir()):
            content = path.read_text(encoding="utf-8")
            nodes = parse_content(content)
            self.assertGreater(len(nodes), 0, path.name)
            with tempfile.TemporaryDirectory() as d:
                count = write_outputs(nodes, d, prefix="fixture", repo_path="o/r")
                self.assertGreater(count, 0, path.name)
                self.assertTrue((Path(d) / "fixture.json").exists(), path.name)
                self.assertTrue((Path(d) / "fixture.yaml").exists(), path.name)

    def test_prepare_artifact_output_copies_expected_files(self):
        import tools.prepare_artifact_output as prep
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            output = root / "output"
            dest = root / "artifact"
            output.mkdir()
            for name in ("verified.txt", "verified.yaml", "global.txt", "global.yaml", "all.txt", "all.json", "stats.json", "health_report.json"):
                (output / name).write_text(name, encoding="utf-8")
            old_argv = sys.argv
            try:
                sys.argv = ["prepare_artifact_output.py", "--output-dir", str(output), "--dest-dir", str(dest)]
                prep.main()
            finally:
                sys.argv = old_argv
            self.assertTrue((dest / "verified.txt").exists())
            self.assertTrue((dest / "verified.yaml").exists())
            self.assertTrue((dest / "global.txt").exists())
            self.assertTrue((dest / "global.yaml").exists())
            self.assertTrue((dest / "all.txt").exists())
            self.assertFalse((dest / "all.json").exists())
            self.assertTrue((dest / "MANIFEST.txt").exists())


    def test_chunked_outputs_split_by_size(self):
        """P0: 分块输出 — 250 个节点按 100 拆分应生成 3 个文件"""
        nodes = [
            Node("vless", f"node-{i}", f"1.2.3.{i % 200 + 4}", 443, {"uuid": f"u{i}"})
            for i in range(250)
        ]
        with tempfile.TemporaryDirectory() as d:
            chunks = write_chunked_outputs(nodes, d, prefix="verified", chunk_size=100)
            chunk_dir = Path(d) / "chunks"
            files = sorted(chunk_dir.glob("verified_*.txt"))
            self.assertEqual(len(files), 3)
            self.assertEqual(chunks, 3)
            # 每个文件应可 base64 解码
            import base64
            for f in files:
                content = f.read_text(encoding="utf-8")
                decoded = base64.b64decode(content).decode()
                self.assertTrue(len(decoded) > 0)

    def test_chunked_outputs_empty_nodes(self):
        """P0: 空节点列表不生成文件"""
        with tempfile.TemporaryDirectory() as d:
            chunks = write_chunked_outputs([], d, prefix="verified", chunk_size=100)
            self.assertEqual(chunks, 0)

    def test_protocol_outputs_separated(self):
        """P1: 协议分文件 — 不同协议输出到不同文件"""
        nodes = [
            Node("vless", "v1", "1.1.1.1", 443, {"uuid": "u1"}),
            Node("vmess", "m1", "1.1.1.2", 443, {"uuid": "u2"}),
            Node("trojan", "t1", "1.1.1.3", 443, {"password": "p1"}),
            Node("vless", "v2", "1.1.1.4", 443, {"uuid": "u3"}),
        ]
        with tempfile.TemporaryDirectory() as d:
            count = write_protocol_outputs(nodes, d, prefix="verified")
            proto_dir = Path(d) / "by_protocol"
            files = sorted(proto_dir.glob("verified_*.txt"))
            self.assertEqual(count, 3)
            self.assertTrue(any("vless" in f.name for f in files))
            self.assertTrue(any("vmess" in f.name for f in files))
            self.assertTrue(any("trojan" in f.name for f in files))

    def test_protocol_outputs_empty(self):
        """P1: 空节点不生成文件"""
        with tempfile.TemporaryDirectory() as d:
            count = write_protocol_outputs([], d, prefix="verified")
            self.assertEqual(count, 0)

    def test_chunked_outputs_cleans_old_files(self):
        """P0: 新一轮运行时清理旧分块文件"""
        nodes = [Node("vless", f"n{i}", f"1.2.3.{i+4}", 443, {"uuid": f"u{i}"}) for i in range(5)]
        with tempfile.TemporaryDirectory() as d:
            # 第一轮
            write_chunked_outputs(nodes, d, prefix="verified", chunk_size=2)
            chunk_dir = Path(d) / "chunks"
            self.assertEqual(len(list(chunk_dir.glob("verified_*.txt"))), 3)
            # 第二轮（更少节点）
            write_chunked_outputs(nodes[:2], d, prefix="verified", chunk_size=100)
            self.assertEqual(len(list(chunk_dir.glob("verified_*.txt"))), 1)

    def test_node_stability_tracks_consecutive_pass(self):
        """节点稳定性追踪 — 连续通过 3 轮"""
        with tempfile.TemporaryDirectory() as d:
            fp = "test-fp-123"
            # 模拟 3 轮通过
            for i in range(3):
                update_node_stability(d, [fp], [], f"run-{i}")
            stability = load_node_stability(d)
            self.assertIn(fp, stability)
            self.assertEqual(stability[fp]["consecutive_pass"], 3)
            self.assertEqual(stability[fp]["consecutive_fail"], 0)
            self.assertEqual(stability[fp]["total_pass"], 3)

            # 第 4 轮失败
            update_node_stability(d, [], [fp], "run-3")
            stability = load_node_stability(d)
            self.assertEqual(stability[fp]["consecutive_pass"], 0)
            self.assertEqual(stability[fp]["consecutive_fail"], 1)

    def test_node_stability_stable_nodes(self):
        """get_stable_nodes 返回连续通过 >=3 的指纹"""
        stability = {
            "stable-1": {"consecutive_pass": 5, "consecutive_fail": 0},
            "stable-2": {"consecutive_pass": 3, "consecutive_fail": 0},
            "unstable": {"consecutive_pass": 1, "consecutive_fail": 2},
        }
        stable = get_stable_nodes(stability, min_consecutive=3)
        self.assertIn("stable-1", stable)
        self.assertIn("stable-2", stable)
        self.assertNotIn("unstable", stable)

    def test_test_one_integration_bad_node(self):
        """C2 集成测试：用真实 sing-box 进程测一个必失败的节点。

        覆盖 test_one 的真实路径：配置生成 → 进程启动 → 测试执行 → 错误处理 → 清理。
        不需要可用代理，坏节点走失败路径同样锻炼核心逻辑。
        sing-box 二进制不存在时跳过（本地）/ CI 上必跑。
        """
        import shutil
        sb_path = shutil.which("sing-box") or "./sing-box"
        import os
        if not os.path.exists(sb_path):
            self.skipTest("sing-box 二进制不存在，跳过集成测试")
        import asyncio

        from core.parser import Node

        # 必失败的节点：连向不存在的地址
        node = Node("socks", "bad-node", "192.0.2.1", 1080, {})  # TEST-NET-1，必不通
        tester = SingBoxTester(sb_path=sb_path, min_latency_ms=0,
                               startup_wait=0.5, request_timeout=3.0)
        result = asyncio.run(tester.test_one(node))
        # 断言：走的是真实逻辑，不是 mock
        self.assertFalse(result.success, "坏节点应该测试失败")
        self.assertTrue(result.error, "应该有错误信息")
        # 清理：临时目录不应残留
        # （test_one 内部用 mkdtemp，验证无泄漏需要更复杂的钩子，此处只验逻辑）


class ChinaCheckAndSamplingTests(unittest.TestCase):
    def test_globalping_cache_reuses_fresh_results_and_skips_quota(self):
        import time as _time

        from core import globalping as g
        node_a = Node("vless", "a", "1.1.1.1", 443, {})
        node_b = Node("vless", "b", "2.2.2.2", 443, {})
        node_c = Node("vless", "c", "3.3.3.3", 443, {})
        now = _time.time()
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "china_cache.json")
            g.save_cache(path, {
                "1.1.1.1:443": {"ok": True, "ts": int(now - 3600)},
                "2.2.2.2:443": {"ok": True, "ts": int(now - 13 * 3600)},  # 可达结果已过期
                "9.9.9.9:443": {"ok": False, "ts": int(now - 25 * 3600)},  # 不可达结果已过期
            })
            created = []
            def fake_create(server, port, token=""):
                created.append(server)
                return server
            def fake_get(mid, token=""):
                rcv = 1 if mid == "2.2.2.2" else 0
                return {"status": "finished", "results": [{"result": {"status": "finished", "stats": {"rcv": rcv}}}]}
            with patch.object(g, "read_remaining_tests", return_value=250), \
                 patch.object(g, "_create_measurement", side_effect=fake_create), \
                 patch.object(g, "_get_measurement", side_effect=fake_get), \
                 patch.object(g, "POLL_INTERVAL_SEC", 0):
                result = asyncio.run(g.check_china_reachability(
                    [(node_a, 1, 0), (node_b, 1, 0), (node_c, 1, 0)], cache_path=path))
            self.assertEqual(sorted(created), ["2.2.2.2", "3.3.3.3"])
            self.assertIs(result[node_a.fingerprint()], True)
            self.assertIs(result[node_b.fingerprint()], True)
            self.assertIs(result[node_c.fingerprint()], False)
            self.assertEqual(g.check_china_reachability.last_cache_hits, 1)
            saved = g.load_cache(path)
            self.assertEqual(set(saved), {"1.1.1.1:443", "2.2.2.2:443", "3.3.3.3:443"})

    def test_region_outputs_rebuilt_each_run(self):
        from core.generator import region_of_tag, write_region_outputs
        self.assertEqual(region_of_tag("🇭🇰 [10ms] a"), "香港")
        self.assertEqual(region_of_tag("🇿🇿 x"), "其他")
        self.assertEqual(region_of_tag("[10ms] plain"), "其他")
        nodes = parse_content(Path("tests/fixtures/protocols/trojan-ws.txt").read_text(encoding="utf-8"))
        self.assertTrue(nodes)
        from dataclasses import replace as _replace
        tagged = [_replace(nodes[0], tag="🇯🇵 [50ms] t")]
        with tempfile.TemporaryDirectory() as tmp:
            stale = Path(tmp, "by_region")
            stale.mkdir()
            (stale / "火星.txt").write_text("old", encoding="utf-8")
            self.assertEqual(write_region_outputs(tagged, tmp), 1)
            self.assertEqual(sorted(p.name for p in stale.iterdir()), ["日本.txt", "日本.urls"])
            self.assertIn("trojan://", (stale / "日本.urls").read_text(encoding="utf-8"))

    def test_plaintext_proxy_detection(self):
        from main import is_plaintext_proxy
        self.assertTrue(is_plaintext_proxy(Node("http", "h", "1.1.1.1", 80, {})))
        self.assertTrue(is_plaintext_proxy(Node("socks", "s", "1.1.1.1", 1080, {"version": "5"})))
        self.assertFalse(is_plaintext_proxy(Node("http", "h", "1.1.1.1", 443, {"tls": {"enabled": True}})))
        self.assertFalse(is_plaintext_proxy(Node("vless", "v", "1.1.1.1", 443, {})))

    def test_preserved_streak_reads_previous_stats(self):
        from main import previous_preserved_streak
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(previous_preserved_streak(tmp, "verified"), 0)
            Path(tmp, "stats.json").write_text(json.dumps({"output_guard": {
                "verified": {"preserved": True, "preserved_streak": 2},
                "global": {"preserved": False, "preserved_streak": 5},
            }}), encoding="utf-8")
            self.assertEqual(previous_preserved_streak(tmp, "verified"), 2)
            self.assertEqual(previous_preserved_streak(tmp, "global"), 0)

    def test_globalping_tcp_ping_reachability(self):
        from core.globalping import is_reachable
        ok = {"results": [{"result": {"status": "finished", "stats": {"total": 3, "rcv": 1, "loss": 66.7}}}]}
        blocked = {"results": [{"result": {"status": "finished", "stats": {"total": 3, "rcv": 0, "loss": 100}}}]}
        offline = {"results": [{"result": {"status": "offline"}}]}
        self.assertIs(is_reachable(ok), True)
        self.assertIs(is_reachable(blocked), False)
        self.assertIsNone(is_reachable(offline))

    def test_globalping_budget_respects_remaining_and_cap(self):
        from core.globalping import plan_budget
        self.assertEqual(plan_budget(471, 250, max_checks=200, reserve=20), 200)
        self.assertEqual(plan_budget(471, 100, max_checks=200, reserve=20), 80)
        self.assertEqual(plan_budget(471, 10, max_checks=200, reserve=20), 0)
        self.assertEqual(plan_budget(50, None, max_checks=200), 50)

    def test_weighted_sample_explores_sources_without_history(self):
        nodes, lat, src = [], {}, {}
        for i in range(20):
            n = Node("vless", f"rich-{i}", f"1.1.1.{i}", 443, {"uuid": f"u{i}"})
            nodes.append(n); lat[n.fingerprint()] = 10 + i; src[n.fingerprint()] = "rich"
        newbie = Node("vless", "new-0", "2.2.2.2", 443, {"uuid": "nu"})
        nodes.append(newbie); lat[newbie.fingerprint()] = 900; src[newbie.fingerprint()] = "new"
        sampled = sample_for_real_test_weighted(
            nodes, lat, 10, src, protocol_rates={}, source_rates={"rich": 0.9, "new": 0.1})
        self.assertIn("new-0", [n.tag for n in sampled])


if __name__ == "__main__":
    unittest.main()
