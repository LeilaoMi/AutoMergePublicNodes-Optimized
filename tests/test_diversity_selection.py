"""多样性选池回归测试。

背景（2026-12-29 实测）：真测通过池被 52014/19999 两个端口占满
（1110 个里 986 个），国内检查每轮 200 个新检查额度全被这两批吃光，
443 端口节点长期排不进检查队列，verified 只剩 2 个。
选池必须按端口 + 网段限流，且限流后仍要补满名额、不浪费额度。
"""
from __future__ import annotations

import asyncio
import collections
import unittest
from unittest.mock import patch

from core.parser import Node
from core.sampling import network_bucket, select_diverse


def _key(item):
    server, port = item
    return port, network_bucket(server)


def _pool(port_counts):
    """按 [(port, count), ...] 顺序生成 (server, port) 池，每项独立 /24。"""
    items = []
    i = 0
    for port, count in port_counts:
        for _ in range(count):
            items.append((f"10.{i // 250}.{i % 250}.7", port))
            i += 1
    return items


class SelectDiverseTests(unittest.TestCase):
    def test_port_cap_lets_minority_ports_in(self):
        pool = _pool([(19999, 90), (443, 10), (8443, 10), (2052, 10), (8388, 10), (47776, 10)])
        selected = select_diverse(pool, 50, _key, window_mult=None)
        counts = collections.Counter(port for _, port in selected)
        self.assertEqual(len(selected), 50)
        # 每端口上限 max(10, 50//5)=10，六个端口供给足够时不超限
        self.assertTrue(all(c <= 10 for c in counts.values()), counts)
        self.assertEqual(counts[443], 10)

    def test_network_cap_limits_single_slash24(self):
        pool = [(f"203.0.113.{i}", 1000 + i) for i in range(50)]
        pool += [(f"198.51.{i}.9", 2000 + i) for i in range(100)]
        selected = select_diverse(pool, 100, _key, window_mult=None)
        in_hot_net = sum(1 for server, _ in selected if server.startswith("203.0.113."))
        self.assertEqual(len(selected), 100)
        # /24 上限 max(3, 100//20)=5，供给足够时不超限
        self.assertEqual(in_hot_net, 5)

    def test_monoculture_pool_still_fills_limit_in_order(self):
        pool = [(f"203.0.113.{i}", 19999) for i in range(100)]
        selected = select_diverse(pool, 30, _key, window_mult=None)
        self.assertEqual(selected, pool[:30])

    def test_window_bounds_how_far_diversity_reaches(self):
        pool = _pool([(19999, 35), (443, 10)])
        windowed = select_diverse(pool, 10, _key, window_mult=3)
        self.assertEqual(len(windowed), 10)
        self.assertTrue(all(port == 19999 for _, port in windowed))
        explored = select_diverse(pool, 10, _key, window_mult=None)
        self.assertIn(443, [port for _, port in explored])

    def test_preserves_original_order_and_never_duplicates(self):
        pool = _pool([(19999, 60), (443, 20), (8443, 20)])
        selected = select_diverse(pool, 40, _key, window_mult=None)
        positions = [pool.index(item) for item in selected]
        self.assertEqual(positions, sorted(positions))
        self.assertEqual(len(set(selected)), len(selected))

    def test_edge_limits(self):
        pool = _pool([(443, 5)])
        self.assertEqual(select_diverse(pool, 0, _key), [])
        self.assertEqual(select_diverse(pool, -3, _key), [])
        self.assertEqual(select_diverse(pool, 99, _key), pool)
        self.assertEqual(select_diverse([], 10, _key), [])


class NetworkBucketTests(unittest.TestCase):
    def test_ipv4_slash24(self):
        self.assertEqual(network_bucket("203.0.113.9"), network_bucket("203.0.113.250"))
        self.assertNotEqual(network_bucket("203.0.113.9"), network_bucket("203.0.114.9"))

    def test_ipv6_slash64(self):
        self.assertEqual(
            network_bucket("2001:db8:1:2::1"), network_bucket("2001:db8:1:2:ffff::9"))
        self.assertNotEqual(
            network_bucket("2001:db8:1:2::1"), network_bucket("2001:db8:1:3::1"))

    def test_domain_normalized_not_mistaken_for_ip(self):
        self.assertEqual(network_bucket("Example.COM."), network_bucket("example.com"))
        self.assertNotEqual(
            network_bucket("203.0.113.9.evil.example"), network_bucket("203.0.113.9"))


class ChinaCheckBudgetTests(unittest.TestCase):
    def test_budget_reaches_minority_port_nodes(self):
        from core import globalping as g

        nodes = []
        for i in range(60):
            nodes.append((Node("shadowsocks", f"ss{i}", f"10.1.{i}.7", 19999, {}), 100.0, 1.0))
        for i in range(10):
            nodes.append((Node("vless", f"v{i}", f"10.2.{i}.7", 443, {}), 300.0, 1.0))
        created = []

        def fake_create(server, port, token=""):
            created.append((server, port))
            return f"{server}:{port}"

        def fake_get(mid, token=""):
            return {"status": "finished",
                    "results": [{"result": {"status": "finished", "stats": {"rcv": 0}}}]}

        with patch.object(g, "read_remaining_tests", return_value=1000), \
                patch.object(g, "_create_measurement", side_effect=fake_create), \
                patch.object(g, "_get_measurement", side_effect=fake_get), \
                patch.object(g, "POLL_INTERVAL_SEC", 0):
            asyncio.run(g.check_china_reachability(nodes, max_checks=50, cache_path=None))
        counts = collections.Counter(port for _, port in created)
        self.assertEqual(len(created), 50)
        # 修复前 50 个额度全被排在前面的 19999 吃光，443 一个都测不到
        self.assertEqual(counts[443], 10)


class BuildOutputNodesDiversityTests(unittest.TestCase):
    def test_global_selection_not_monoculture(self):
        import main as m

        valid = []
        i = 0
        for port, count in [(52014, 90), (443, 20), (8443, 20), (2052, 20)]:
            for _ in range(count):
                node = Node("vless", f"n{i}", f"10.{i // 250}.{i % 250}.7", port, {})
                valid.append((node, 100.0 + i, 1.0))
                i += 1
        out = m.build_output_nodes(valid, {}, 50)
        counts = collections.Counter(n.server_port for n in out)
        self.assertEqual(len(out), 50)
        self.assertGreaterEqual(counts[443], 10)


class SourceCleanupTests(unittest.TestCase):
    def test_dead_sources_disabled_and_ermaozi_capped(self):
        from core.fetcher import load_sources

        by_name = {s.name: s for s in load_sources("config/sources.yaml")}
        for name in ("moneyfly1-collectSub", "tg-ISVvpn", "chromego_merge"):
            self.assertFalse(by_name[name].enabled, name)
        self.assertEqual(by_name["ermaozi"].max_nodes, 200)


if __name__ == "__main__":
    unittest.main()
