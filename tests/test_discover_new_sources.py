"""自动发现新订阅源的回归测试。

覆盖 plan 里的全部门禁：仓库信誉、URL 白名单、试抓解析、净增量、连通率、
容量封顶、配置追加与日志，以及 GitHub 客户端的分页/错误处理。
所有网络调用都用假 transport 或假 deps，不联网、不需要 sing-box。
"""
from __future__ import annotations

import asyncio
import base64
import contextlib
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.discovery import (
    DISCOVERY_LOG_KEEP,
    AcceptedSource,
    DiscoveryError,
    DiscoveryPolicy,
    GitHubClient,
    RepoInfo,
    TreeFile,
    append_discovery_log,
    append_source_entries,
    assess_nodes,
    build_raw_url,
    build_source_entry,
    build_source_name,
    capacity_remaining,
    connectivity_rejection,
    count_active_sources,
    disabled_source_urls,
    dump_discovery_log,
    extract_source_urls,
    extract_whitelisted_urls,
    historical_removed_urls,
    load_discovery_log,
    load_sources_entries,
    normalize_source_url,
    parse_api_time,
    repo_rejection_reason,
    select_candidate_paths,
    select_sample,
    sources_list_is_valid,
    unique_source_name,
    url_rejection_reason,
)
from core.parser import parse_content
from tests._page_fakes import page_commits  # noqa: E402
from tools.discover_new_sources import (
    DiscoveryDeps,
    build_parser,
    collect_candidates,
    evaluate_candidate,
    load_pool_fingerprints,
    run_discovery,
    validate_candidate_config,
)
from tools.validate_config import validate_sources

NOW = datetime(2026, 12, 17, tzinfo=UTC)
POLICY = DiscoveryPolicy()


def _repo(**overrides: Any) -> RepoInfo:
    defaults: dict[str, Any] = {
        "full_name": "owner/repo",
        "stars": 10,
        "fork": False,
        "archived": False,
        "created_at": NOW - timedelta(days=400),
        "pushed_at": NOW - timedelta(days=1),
        "default_branch": "main",
    }
    defaults.update(overrides)
    return RepoInfo(**defaults)


def _api_time(value: datetime) -> str:
    return value.strftime("%Y-%m-%dT%H:%M:%SZ")


def _node_text(count: int, offset: int = 0) -> str:
    lines = []
    for index in range(offset, offset + count):
        lines.append(
            f"vless://00000000-0000-0000-0000-{index:012d}@1.2.3.{(index % 250) + 1}:443"
            f"?encryption=none&security=tls&sni=example.com#node-{index}"
        )
    return "\n".join(lines)


def _base64_file(text: str) -> dict[str, Any]:
    return {
        "encoding": "base64",
        "content": base64.b64encode(text.encode("utf-8")).decode("ascii"),
    }


class RepoGateTests(unittest.TestCase):
    def test_fork_rejected(self):
        self.assertEqual(repo_rejection_reason(_repo(fork=True), NOW, POLICY), "repo-fork")

    def test_archived_rejected(self):
        self.assertEqual(repo_rejection_reason(_repo(archived=True), NOW, POLICY), "repo-archived")

    def test_missing_timestamps_rejected(self):
        self.assertEqual(repo_rejection_reason(_repo(pushed_at=None), NOW, POLICY), "repo-missing-timestamps")

    def test_stale_rejected(self):
        repo = _repo(pushed_at=NOW - timedelta(days=31))
        self.assertEqual(repo_rejection_reason(repo, NOW, POLICY), "repo-stale")

    def test_recent_push_boundary_accepted(self):
        repo = _repo(pushed_at=NOW - timedelta(days=30))
        self.assertIsNone(repo_rejection_reason(repo, NOW, POLICY))

    def test_starred_young_repo_accepted(self):
        repo = _repo(stars=3, created_at=NOW - timedelta(days=2))
        self.assertIsNone(repo_rejection_reason(repo, NOW, POLICY))

    def test_young_unstarred_repo_rejected(self):
        repo = _repo(stars=2, created_at=NOW - timedelta(days=29))
        self.assertEqual(repo_rejection_reason(repo, NOW, POLICY), "repo-young-unstarred:2star/29d")

    def test_old_unstarred_repo_accepted(self):
        repo = _repo(stars=0, created_at=NOW - timedelta(days=30))
        self.assertIsNone(repo_rejection_reason(repo, NOW, POLICY))

    def test_repo_from_api_parses_fields(self):
        repo = RepoInfo.from_api(
            {
                "full_name": "foo/bar",
                "stargazers_count": "7",
                "fork": False,
                "archived": True,
                "created_at": _api_time(NOW - timedelta(days=90)),
                "pushed_at": _api_time(NOW),
                "default_branch": "master",
            }
        )
        assert repo is not None
        self.assertEqual(repo.stars, 7)
        self.assertTrue(repo.archived)
        self.assertEqual(repo.default_branch, "master")
        self.assertEqual(repo.created_at, datetime(2026, 9, 18, tzinfo=UTC))

    def test_repo_from_api_rejects_missing_name(self):
        self.assertIsNone(RepoInfo.from_api({"full_name": ""}))

    def test_naive_timestamp_treated_as_utc(self):
        self.assertEqual(parse_api_time("2026-12-01T00:00:00"), datetime(2026, 12, 1, tzinfo=UTC))
        self.assertIsNone(parse_api_time("not-a-date"))
        self.assertIsNone(parse_api_time(123))


class UrlGateTests(unittest.TestCase):
    def test_accepts_raw_gist_and_jsdelivr(self):
        urls = [
            "https://raw.githubusercontent.com/owner/repo/main/sub.txt",
            "https://gist.githubusercontent.com/owner/abc123/raw/sub.txt",
            "https://cdn.jsdelivr.net/gh/owner/repo@main/sub.txt",
        ]
        for url in urls:
            with self.subTest(url=url):
                self.assertIsNone(url_rejection_reason(url))

    def test_rejects_http(self):
        self.assertEqual(
            url_rejection_reason("http://raw.githubusercontent.com/owner/repo/main/sub.txt"),
            "url-not-https:http",
        )

    def test_rejects_credentials(self):
        self.assertEqual(
            url_rejection_reason("https://user:pass@raw.githubusercontent.com/owner/repo/main/sub.txt"),
            "url-credentials",
        )

    def test_rejects_ip_host(self):
        self.assertEqual(url_rejection_reason("https://198.51.100.7/owner/repo/main/sub.txt"), "url-ip-host")

    def test_rejects_short_link(self):
        self.assertEqual(url_rejection_reason("https://bit.ly/abc/sub.txt"), "url-short-link")

    def test_rejects_unknown_host(self):
        self.assertEqual(
            url_rejection_reason("https://example.com/owner/repo/main/sub.txt"),
            "url-host-not-allowed:example.com",
        )

    def test_rejects_lookalike_host(self):
        self.assertEqual(
            url_rejection_reason("https://raw.githubusercontent.com.evil.com/owner/repo/main/sub.txt"),
            "url-host-not-allowed:raw.githubusercontent.com.evil.com",
        )

    def test_rejects_localhost(self):
        self.assertEqual(url_rejection_reason("https://localhost/a/b/main/sub.txt"), "url-host-not-allowed:localhost")

    def test_rejects_shallow_path(self):
        self.assertEqual(
            url_rejection_reason("https://raw.githubusercontent.com/owner/repo/sub.txt"),
            "url-path-too-shallow",
        )

    def test_rejects_path_traversal(self):
        self.assertEqual(
            url_rejection_reason("https://raw.githubusercontent.com/owner/repo/main/..%2Fsecret.txt"),
            "url-path-traversal",
        )

    def test_rejects_non_ascii_path(self):
        self.assertEqual(
            url_rejection_reason("https://raw.githubusercontent.com/owner/repo/main/%E8%8A%82%E7%82%B9.txt"),
            "url-non-ascii-path",
        )

    def test_rejects_empty_and_too_long(self):
        self.assertEqual(url_rejection_reason("   "), "url-empty")
        self.assertEqual(url_rejection_reason("https://raw.githubusercontent.com/" + "a" * 3000), "url-too-long")

    def test_normalize_url(self):
        self.assertEqual(
            normalize_source_url(" HTTPS://RAW.GitHubUserContent.com/Owner/Repo/main/sub.txt#frag "),
            "https://raw.githubusercontent.com/Owner/Repo/main/sub.txt",
        )

    def test_normalize_tolerates_bad_port(self):
        # README 里一条带坏端口的链接不能把整轮发现搞崩
        self.assertEqual(
            normalize_source_url("https://raw.githubusercontent.com:bad/o/r/main/sub.txt"),
            "https://raw.githubusercontent.com:bad/o/r/main/sub.txt",
        )
        self.assertEqual(url_rejection_reason("https://raw.githubusercontent.com:bad/o/r/main/sub.txt"), "url-invalid")

    def test_rejects_percent_encoded_url(self):
        # fetcher.Source.resolved_url 会把含 % 的整个 URL 当日期模板交给 strftime
        self.assertEqual(
            url_rejection_reason("https://raw.githubusercontent.com/o/r/main/dir%20with%20space/sub.txt"),
            "url-encoded-url",
        )
        # 查询参数里的百分号同样会被 strftime 改写
        self.assertEqual(
            url_rejection_reason("https://raw.githubusercontent.com/o/r/main/sub.txt?path=a%2Fb"),
            "url-encoded-url",
        )

    def test_normalize_drops_default_https_port(self):
        self.assertEqual(
            normalize_source_url("https://raw.githubusercontent.com:443/o/r/main/sub.txt"),
            "https://raw.githubusercontent.com/o/r/main/sub.txt",
        )
        self.assertEqual(
            normalize_source_url("https://raw.githubusercontent.com:8443/o/r/main/sub.txt"),
            "https://raw.githubusercontent.com:8443/o/r/main/sub.txt",
        )

    def test_extract_whitelisted_urls_filters_and_dedupes(self):
        text = (
            "see https://raw.githubusercontent.com/owner/repo/main/sub.txt).\n"
            "again https://raw.githubusercontent.com/owner/repo/main/sub.txt\n"
            "bad https://example.com/owner/repo/main/sub.txt\n"
            "bad http://raw.githubusercontent.com/owner/repo/main/second.txt\n"
            "also https://cdn.jsdelivr.net/gh/owner/repo@main/third.yaml\n"
        )
        found = extract_whitelisted_urls(text, limit=5)
        self.assertEqual(
            found,
            [
                "https://raw.githubusercontent.com/owner/repo/main/sub.txt",
                "https://cdn.jsdelivr.net/gh/owner/repo@main/third.yaml",
            ],
        )

    def test_extract_whitelisted_urls_respects_limit(self):
        text = "\n".join(f"https://raw.githubusercontent.com/o/r/main/f{index}.txt" for index in range(5))
        self.assertEqual(len(extract_whitelisted_urls(text, limit=2)), 2)


class TreeSelectionTests(unittest.TestCase):
    def test_prefers_aggregate_over_country_fragments(self):
        files = [
            TreeFile("Countrys/Albania.txt", 5000),
            TreeFile("Countrys/Algeria.txt", 5000),
            TreeFile("all_configs.txt", 50000),
        ]
        self.assertEqual(select_candidate_paths(files, max_paths=1), ["all_configs.txt"])

    def test_filters_noise(self):
        files = [
            TreeFile("README.md", 9000),
            TreeFile("LICENSE", 2000),
            TreeFile(".github/workflows/update.yml", 4000),
            TreeFile("docs/sub.txt", 5000),
            TreeFile("node_modules/pkg/all.txt", 5000),
            TreeFile("assets/logo.png", 5000),
            TreeFile("tiny.txt", 10),
            TreeFile("huge/sub.txt", 9 * 1024 * 1024),
        ]
        self.assertEqual(select_candidate_paths(files, max_paths=5), [])

    def test_prefers_root_and_limits(self):
        files = [
            TreeFile("deep/nested/path/sub.txt", 5000),
            TreeFile("clash.yaml", 5000),
            TreeFile("sub.txt", 5000),
        ]
        self.assertEqual(select_candidate_paths(files, max_paths=2), ["sub.txt", "clash.yaml"])

    def test_zero_max_paths(self):
        self.assertEqual(select_candidate_paths([TreeFile("sub.txt", 5000)], max_paths=0), [])

    def test_build_raw_url_quotes(self):
        self.assertEqual(
            build_raw_url("owner/repo", "main", "dir with space/sub.txt"),
            "https://raw.githubusercontent.com/owner/repo/main/dir%20with%20space/sub.txt",
        )


class NamingTests(unittest.TestCase):
    def test_build_source_name(self):
        self.assertEqual(build_source_name("SoliSpirit/SolVPN", "all_configs.txt"), "SoliSpirit-all_configs")
        # 非 ASCII 段被折叠成连字符后再去掉首尾符号
        self.assertEqual(build_source_name("owner/repo", "dir/中文 名.txt"), "owner")

    def test_build_source_name_truncates(self):
        name = build_source_name("a" * 80 + "/repo", "sub.txt")
        self.assertLessEqual(len(name), 60)

    def test_unique_source_name_adds_suffix(self):
        taken = {"owner-sub", "owner-sub-2"}
        self.assertEqual(unique_source_name("owner-sub", taken), "owner-sub-3")


class NodeGateTests(unittest.TestCase):
    def test_too_few_nodes(self):
        reason, assessment = assess_nodes(_node_text(14), set(), POLICY)
        self.assertEqual(reason, "too-few-nodes:14<15")
        self.assertEqual(assessment.parsed, 14)
        self.assertEqual(assessment.new_nodes, 14)

    def test_too_few_net_new_nodes(self):
        pool = {node.fingerprint() for node in parse_content(_node_text(15))}
        reason, assessment = assess_nodes(_node_text(20), pool, POLICY)
        self.assertEqual(reason, "too-few-net-new-nodes:5<10")
        self.assertEqual(assessment.duplicate, 15)

    def test_threshold_accepted(self):
        reason, assessment = assess_nodes(_node_text(15), set(), POLICY)
        self.assertIsNone(reason)
        self.assertEqual(assessment.new_nodes, 15)

    def test_duplicates_inside_candidate_count_once(self):
        text = _node_text(10) + "\n" + _node_text(10)
        reason, assessment = assess_nodes(text, set(), POLICY)
        self.assertIsNone(reason)
        self.assertEqual(assessment.parsed, 20)
        self.assertEqual(assessment.new_nodes, 10)
        self.assertEqual(assessment.duplicate, 10)

    def test_empty_content(self):
        reason, assessment = assess_nodes("", set(), POLICY)
        self.assertEqual(reason, "too-few-nodes:0<15")
        self.assertEqual(assessment.parsed, 0)

    def test_private_ip_nodes_are_not_counted_as_new(self):
        # 10 个私网/云元数据地址节点 + 15 个公网节点（5 个已在池子里）：净新增只能算池外那 5 个
        private = "\n".join(
            f"vless://00000000-0000-0000-0000-{index:012d}@10.0.0.{index + 1}:443?encryption=none&security=tls#p{index}"
            for index in range(10)
        )
        metadata = "vless://00000000-0000-0000-0000-000000009999@169.254.169.254:80?encryption=none#meta"
        text = private + "\n" + metadata + "\n" + _node_text(15, offset=700)
        pool = {node.fingerprint() for node in parse_content(_node_text(10, offset=700))}
        reason, assessment = assess_nodes(text, pool, POLICY)
        self.assertEqual(assessment.parsed, 26)
        self.assertEqual(assessment.ssrf_blocked, 11)
        self.assertEqual(assessment.new_nodes, 5)
        self.assertEqual(reason, "too-few-net-new-nodes:5<10")

    def test_select_sample_spreads_protocols(self):
        # 20 个 vless（优先级最高）+ 2 个 ss（优先级最低，排序后落在名额之外）
        text = _node_text(20) + "\n" + "\n".join(
            f"ss://YWVzLTI1Ni1nY206cGFzc3dvcmQ{index}=@198.18.0.{index + 1}:8388#ss{index}" for index in range(2)
        )
        nodes = parse_content(text)
        self.assertGreater(len(nodes), 20)
        sample = select_sample(nodes, 5)
        self.assertEqual(len(sample), 5)
        self.assertEqual(len({node.fingerprint() for node in sample}), 5)
        self.assertEqual(len({node.type for node in sample}), 2)  # ss 也拿到名额

    def test_select_sample_returns_all_when_small(self):
        nodes = parse_content(_node_text(3))
        self.assertEqual([node.fingerprint() for node in select_sample(nodes, 10)],
                         [node.fingerprint() for node in nodes])

    def test_select_sample_deterministic(self):
        nodes = parse_content(_node_text(40))
        first = [node.fingerprint() for node in select_sample(nodes, 7)]
        second = [node.fingerprint() for node in select_sample(list(reversed(nodes)), 7)]
        self.assertEqual(first, second)

    def test_select_sample_zero(self):
        self.assertEqual(select_sample(parse_content(_node_text(5)), 0), [])

    def test_connectivity_gate(self):
        self.assertIsNone(connectivity_rejection(3, 12, POLICY))
        self.assertIsNone(connectivity_rejection(3, 30, POLICY))  # 正好 10%
        self.assertEqual(connectivity_rejection(2, 12, POLICY), "low-connectivity:2/12")
        self.assertEqual(connectivity_rejection(2, 40, POLICY), "low-connectivity:2/40")
        self.assertEqual(connectivity_rejection(0, 0, POLICY), "no-sample")


class CapacityAndConfigTests(unittest.TestCase):
    def test_count_active_sources(self):
        entries = [
            {"url": "https://a/1"},
            {"url": "https://a/2", "enabled": False},
            {"url": "https://a/3", "enabled": True},
            {"url": ""},
        ]
        self.assertEqual(count_active_sources(entries), 2)

    def test_capacity_remaining(self):
        self.assertEqual(capacity_remaining(87, POLICY), 3)
        self.assertEqual(capacity_remaining(118, POLICY), 2)
        self.assertEqual(capacity_remaining(120, POLICY), 0)
        self.assertEqual(capacity_remaining(130, POLICY), 0)

    def test_build_source_entry(self):
        source = AcceptedSource("https://x/y", "name", 30, 20, 12, 5)
        self.assertEqual(
            build_source_entry(source, date(2026, 12, 21)),
            {"url": "https://x/y", "name": "name", "kind": "url", "discovered": "2026-12-21"},
        )

    def test_append_preserves_original_text(self):
        original = "sources:\n- url: https://a/1\n  name: a\n  kind: url\n"
        entry = {"url": "https://b/2", "name": "b", "kind": "url", "discovered": "2026-12-21"}
        appended = append_source_entries(original, [entry])
        self.assertTrue(appended.startswith(original))
        self.assertIn("- url: https://b/2\n  name: b\n  kind: url\n  discovered: 2026-12-21\n", appended)

    def test_append_reuses_two_space_indent(self):
        original = "sources:\n  - url: https://a/1\n    name: a\n    kind: url\n"
        appended = append_source_entries(original, [{"url": "https://b/2", "name": "b", "kind": "url"}])
        self.assertIn("  - url: https://b/2\n    name: b\n    kind: url\n", appended)
        tmp = Path(tempfile.mkdtemp()) / "sources.yaml"
        self.addCleanup(shutil.rmtree, tmp.parent, ignore_errors=True)
        tmp.write_text(appended, encoding="utf-8")
        self.assertEqual(validate_sources(str(tmp)), [])

    def test_append_expands_inline_empty_list(self):
        appended = append_source_entries(
            "sources: []\n", [{"url": "https://b/2", "name": "b", "kind": "url", "discovered": "2026-12-21"}]
        )
        tmp = Path(tempfile.mkdtemp()) / "sources.yaml"
        self.addCleanup(shutil.rmtree, tmp.parent, ignore_errors=True)
        tmp.write_text(appended, encoding="utf-8")
        self.assertEqual(validate_sources(str(tmp)), [])
        self.assertEqual(load_sources_entries(appended)[0]["url"], "https://b/2")

    def test_sources_list_validity(self):
        self.assertTrue(sources_list_is_valid("sources: []\n"))
        self.assertTrue(sources_list_is_valid("sources:\n- url: https://a/1\n"))
        self.assertFalse(sources_list_is_valid("sources: [\n"))

    def test_append_without_trailing_newline(self):
        original = "sources:\n- url: https://a/1"
        appended = append_source_entries(original, [{"url": "https://b/2", "name": "b", "kind": "url"}])
        self.assertTrue(appended.startswith(original + "\n"))

    def test_append_empty_entries_is_noop(self):
        original = "sources: []\n"
        self.assertEqual(append_source_entries(original, []), original)

    def test_appended_config_passes_validate(self):
        original = "sources:\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n  name: a\n  kind: url\n"
        source = AcceptedSource("https://raw.githubusercontent.com/c/d/main/sub.txt", "c-sub", 20, 20, 12, 4)
        appended = append_source_entries(original, [build_source_entry(source, date(2026, 12, 21))])
        tmp = Path(tempfile.mkdtemp()) / "sources.yaml"
        self.addCleanup(shutil.rmtree, tmp.parent, ignore_errors=True)
        tmp.write_text(appended, encoding="utf-8")
        self.assertEqual(validate_sources(str(tmp)), [])

    def test_validate_candidate_config_rejects_duplicates(self):
        original = "sources:\n- url: https://a/1\n  name: same\n  kind: url\n"
        bad = original + "- url: https://a/1\n  name: same\n  kind: url\n  discovered: 2026-12-21\n"
        tmp = Path(tempfile.mkdtemp()) / "sources.yaml"
        self.addCleanup(shutil.rmtree, tmp.parent, ignore_errors=True)
        tmp.write_text(original, encoding="utf-8")
        with self.assertRaises(DiscoveryError):
            validate_candidate_config(tmp, bad)

    def test_extract_source_urls_handles_string_entries(self):
        text = "sources:\n- https://a/1\n- url: https://a/2\n  name: two\n"
        self.assertEqual(extract_source_urls(text), {"https://a/1", "https://a/2"})

    def test_extract_source_urls_falls_back_on_broken_yaml(self):
        text = "sources: [\n- url: https://a/1\n"
        self.assertEqual(extract_source_urls(text), {"https://a/1"})

    def test_disabled_source_urls(self):
        text = (
            "sources:\n"
            "- url: https://a/1\n  name: one\n  kind: url\n"
            "- url: https://a/2\n  name: two\n  kind: url\n  enabled: false\n"
        )
        self.assertEqual(disabled_source_urls(text), {"https://a/2"})

    def test_historical_removed_urls(self):
        old = "sources:\n- url: https://a/1\n- url: https://a/2\n"
        current = "sources:\n- url: https://a/2\n"
        self.assertEqual(historical_removed_urls([("sha-old", old)], current), {"https://a/1"})

    def test_historical_removed_urls_without_history(self):
        current = "sources:\n- url: https://a/2\n"
        self.assertEqual(historical_removed_urls([], current), set())


class DiscoveryLogTests(unittest.TestCase):
    def test_append_keeps_last_records(self):
        records = [{"run": index} for index in range(DISCOVERY_LOG_KEEP)]
        merged = append_discovery_log(records, {"run": "new"})
        self.assertEqual(len(merged), DISCOVERY_LOG_KEEP)
        self.assertEqual(merged[-1], {"run": "new"})
        self.assertNotIn({"run": 0}, merged)

    def test_append_keeps_older_records(self):
        merged = append_discovery_log([{"run": 1}], {"run": 2}, keep=2)
        self.assertEqual(merged, [{"run": 1}, {"run": 2}])

    def test_load_missing_is_empty_and_broken_raises(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        self.assertEqual(load_discovery_log(tmp / "missing.json"), [])
        broken = tmp / "broken.json"
        broken.write_text("{not json", encoding="utf-8")
        with self.assertRaises(DiscoveryError):
            load_discovery_log(broken)

    def test_load_accepts_legacy_list(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        legacy = tmp / "log.json"
        legacy.write_text(json.dumps([{"run": 1}, "junk"]), encoding="utf-8")
        self.assertEqual(load_discovery_log(legacy), [{"run": 1}])

    def test_dump_round_trip(self):
        payload = json.loads(dump_discovery_log([{"run": 1}]))
        self.assertEqual(payload, {"runs": [{"run": 1}]})


def _transport(routes: list[tuple[str, Any]], default_status: int = 404) -> Any:
    """按前缀匹配的假 transport；payload 可以是值或 url -> 值的函数。"""

    def _handler(url: str) -> tuple[int, bytes]:
        for prefix, payload in routes:
            if prefix.startswith("="):
                if url != f"https://api.github.com{prefix[1:]}":
                    continue
            elif prefix not in url:
                continue
            body = payload(url) if callable(payload) else payload
            if body is None:
                return default_status, b'{"message":"error"}'
            return 200, json.dumps(page_commits(url, body)).encode("utf-8")
        return 404, b'{"message":"Not Found"}'

    return _handler


class GitHubClientTests(unittest.TestCase):
    def test_search_parses_repositories(self):
        items = [
            {
                "full_name": "owner/repo",
                "stargazers_count": 5,
                "fork": False,
                "archived": False,
                "created_at": _api_time(NOW - timedelta(days=100)),
                "pushed_at": _api_time(NOW),
                "default_branch": "main",
            },
            "junk",
        ]
        client = GitHubClient(transport=_transport([("/search/repositories", {"items": items})]))
        repos = client.search_repositories("q", per_page=5)
        self.assertEqual([repo.full_name for repo in repos], ["owner/repo"])

    def test_search_rate_limited_records_error(self):
        client = GitHubClient(transport=lambda url: (403, b'{"message":"rate limit"}'))
        self.assertEqual(client.search_repositories("q"), [])
        self.assertTrue(client.errors[0].startswith("http-403"))

    def test_search_bad_json_records_error(self):
        client = GitHubClient(transport=lambda url: (200, b"not-json"))
        self.assertEqual(client.search_repositories("q"), [])
        self.assertTrue(client.errors[0].startswith("bad-json"))

    def test_list_tree_filters_blobs(self):
        tree = {
            "tree": [
                {"path": "sub.txt", "type": "blob", "size": 5000},
                {"path": "dir", "type": "tree"},
                {"path": "no-size.txt", "type": "blob"},
            ]
        }
        client = GitHubClient(transport=_transport([("/git/trees/", tree)]))
        files = client.list_tree("owner/repo", "main")
        self.assertEqual(files, [TreeFile("sub.txt", 5000), TreeFile("no-size.txt", 0)])

    def test_list_file_commits_respects_limit_and_flags_truncation(self):
        commits = [{"sha": f"sha{index}"} for index in range(4)]
        client = GitHubClient(transport=_transport([("/commits?", commits)]))
        history = client.list_file_commits("owner/repo", "config/sources.yaml", limit=2)
        self.assertEqual(history.shas, ["sha0", "sha1"])
        self.assertTrue(history.truncated)

    def test_list_file_commits_complete_history_not_truncated(self):
        commits = [{"sha": f"sha{index}"} for index in range(2)]
        client = GitHubClient(transport=_transport([("/commits?", commits)]))
        history = client.list_file_commits("owner/repo", "config/sources.yaml", limit=5)
        self.assertEqual(history.shas, ["sha0", "sha1"])
        self.assertFalse(history.truncated)

    def test_list_file_commits_marks_page_cap_as_truncated(self):
        # 每页都满 100 条，10 页用满仍无法确认末页 → 必须标截断
        commits = [{"sha": f"sha{index}"} for index in range(100)]
        client = GitHubClient(transport=_transport([("/commits?", commits)]))
        history = client.list_file_commits("owner/repo", "config/sources.yaml", limit=1000)
        self.assertEqual(len(history.shas), 1000)
        self.assertTrue(history.truncated)

    def test_list_file_commits_non_positive_limit_is_truncated(self):
        client = GitHubClient(transport=_transport([("/commits?", [{"sha": "sha0"}])]))
        history = client.list_file_commits("owner/repo", "config/sources.yaml", limit=0)
        self.assertEqual(history.shas, [])
        self.assertTrue(history.truncated)

    def test_list_file_commits_stops_on_error(self):
        # 请求失败不是“历史读完了”：标 truncated 并记错误，调用方据此中止本轮。
        client = GitHubClient(transport=lambda url: (500, b""))
        history = client.list_file_commits("owner/repo", "config/sources.yaml", limit=5)
        self.assertEqual(history.shas, [])
        self.assertTrue(history.truncated)
        self.assertTrue(client.errors)

    def test_file_text_decodes_base64(self):
        payload = _base64_file("sources: []\n")
        client = GitHubClient(transport=_transport([("/contents/", payload)]))
        self.assertEqual(client.file_text("owner/repo", "config/sources.yaml", "sha"), "sources: []\n")

    def test_file_text_rejects_non_base64(self):
        # 第六轮 A2：编码不是 base64 时不再静默返回 None（会被当成"这个版本没记录"）
        client = GitHubClient(transport=_transport([("/contents/", {"encoding": "none"})]))
        with self.assertRaises(DiscoveryError):
            client.file_text("owner/repo", "config/sources.yaml", "sha")

    def test_file_text_absent_in_commit_is_not_an_error(self):
        client = GitHubClient(transport=lambda url: (404, b'{"message":"Not Found"}'))
        self.assertIsNone(client.file_text("owner/repo", "config/sources.yaml", "sha"))
        self.assertEqual(client.errors, [])

    def test_file_text_server_error_is_recorded(self):
        client = GitHubClient(transport=lambda url: (500, b"boom"))
        self.assertIsNone(client.file_text("owner/repo", "config/sources.yaml", "sha"))
        self.assertTrue(client.errors[0].startswith("http-500"))


CONFIG_TEXT = """sources:
- url: https://raw.githubusercontent.com/existing/one/main/sub.txt
  name: existing-one
  kind: url
- url: https://raw.githubusercontent.com/existing/two/main/clash.yaml
  name: existing-two
  kind: url
"""

HISTORY_CONFIG_TEXT = """sources:
- url: https://raw.githubusercontent.com/existing/one/main/sub.txt
  name: existing-one
  kind: url
- url: https://raw.githubusercontent.com/owner3/repo3/main/sub.txt
  name: owner3-sub
  kind: url
"""


def _repo_payload(full_name: str, stars: int = 10) -> dict[str, Any]:
    return {
        "full_name": full_name,
        "stargazers_count": stars,
        "fork": False,
        "archived": False,
        "created_at": _api_time(NOW - timedelta(days=300)),
        "pushed_at": _api_time(NOW - timedelta(days=1)),
        "default_branch": "main",
    }


def _bulk_sources(count: int) -> str:
    return "".join(
        f"- url: https://raw.githubusercontent.com/bulk/{index}/main/sub.txt\n  name: bulk-{index}\n  kind: url\n"
        for index in range(count)
    )


class RunDiscoveryTests(unittest.TestCase):
    def setUp(self):
        # 工具只按固定相对路径读写，单测把临时目录当成仓库根
        self.work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.work, ignore_errors=True)
        (self.work / "config").mkdir()
        (self.work / "output").mkdir()
        self.config = self.work / "config/sources.yaml"
        self.config.write_text(CONFIG_TEXT, encoding="utf-8")
        self.pool = self.work / "output/all.urls"
        self.pool.write_text(_node_text(8, offset=500), encoding="utf-8")
        self.log = self.work / "output/source_discovery_log.json"
        self.repo = "LeilaoMi/AutoMergePublicNodes-Optimized"
        self.cwd = os.getcwd()
        os.chdir(self.work)
        self.addCleanup(os.chdir, self.cwd)

    def _client(self) -> GitHubClient:
        search_items = [
            _repo_payload("owner1/repo1"),
            _repo_payload("owner2/repo2"),
            _repo_payload("owner3/repo3"),  # 历史移除过，应被黑名单挡住
            _repo_payload("owner4/repo4"),  # 内容是池子里已有的节点
        ]

        def _search(url: str) -> dict[str, Any]:
            # 只让第一组关键词命中，避免同一个仓库被三组关键词重复计入
            return {"items": search_items} if "v2ray" in url else {"items": []}

        routes: list[tuple[str, Any]] = [
            (f"/repos/{self.repo}/commits?", [{"sha": "hist1"}]),
            (f"/repos/{self.repo}/contents/config/sources.yaml", _base64_file(HISTORY_CONFIG_TEXT)),
            ("/search/repositories", _search),
            (
                "/repos/owner1/repo1/git/trees/main",
                {"tree": [{"path": "sub.txt", "type": "blob", "size": 9000}]},
            ),
            (
                "/repos/owner2/repo2/git/trees/main",
                {"tree": [{"path": "README.md", "type": "blob", "size": 9000}]},
            ),
            (
                "/repos/owner2/repo2/contents/README.md",
                _base64_file("subscription: https://raw.githubusercontent.com/owner2/repo2/main/all.txt\n"),
            ),
            ("=/repos/owner2/repo2", _repo_payload("owner2/repo2")),
            (
                "/repos/owner3/repo3/git/trees/main",
                {"tree": [{"path": "sub.txt", "type": "blob", "size": 9000}]},
            ),
            (
                "/repos/owner4/repo4/git/trees/main",
                {"tree": [{"path": "sub.txt", "type": "blob", "size": 9000}]},
            ),
        ]
        return GitHubClient(transport=_transport(routes))

    def _args(self, *extra: str):
        return build_parser().parse_args(
            [
                "--today", "2026-12-21",
                "--sample-size", "6",
                "--repo", self.repo,
                *extra,
            ]
        )

    def _deps(self, *, passed: int = 4, fetch_ok: bool = True) -> DiscoveryDeps:
        contents = {
            "https://raw.githubusercontent.com/owner1/repo1/main/sub.txt": _node_text(20, offset=1000),
            "https://raw.githubusercontent.com/owner2/repo2/main/all.txt": _node_text(20, offset=2000),
            "https://raw.githubusercontent.com/owner4/repo4/main/sub.txt": _node_text(8, offset=500)
            + "\n"
            + _node_text(9, offset=3000),
        }

        async def _fetch(url: str, timeout: int) -> tuple[bool, str, int]:
            if not fetch_ok:
                return False, "timeout", 0
            text = contents.get(url)
            if text is None:
                return False, "HTTP 404", 0
            return True, text, len(text)

        async def _test(nodes):
            return [index < passed for index, _ in enumerate(nodes)]

        return DiscoveryDeps(client=self._client(), fetch_text=_fetch, test_nodes=_test)

    def _run(self, args, deps: DiscoveryDeps) -> dict[str, Any]:
        # 冻结时钟：假仓库的 pushed_at 是 NOW，不注入的话 30 天后会全部变成 repo-stale
        with contextlib.redirect_stdout(io.StringIO()):
            return asyncio.run(run_discovery(args, deps, now=NOW))

    def test_apply_writes_two_sources_and_log(self):
        report = self._run(self._args("--apply"), self._deps())
        self.assertTrue(report["written"])
        self.assertEqual([source["name"] for source in report["accepted"]], ["owner1-sub", "owner2-all"])

        text = self.config.read_text(encoding="utf-8")
        self.assertTrue(text.startswith(CONFIG_TEXT))
        self.assertIn("discovered: 2026-12-21", text)
        self.assertEqual(validate_sources(str(self.config)), [])

        log = json.loads(self.log.read_text(encoding="utf-8"))
        self.assertEqual(len(log["runs"]), 1)
        run = log["runs"][0]
        self.assertEqual(run["active_sources_before"], 2)
        self.assertEqual(run["active_sources_after"], 4)
        self.assertEqual(len(run["accepted"]), 2)
        reasons = {item["url"]: item["reason"] for item in run["rejected"]}
        self.assertTrue(reasons["https://raw.githubusercontent.com/owner4/repo4/main/sub.txt"].startswith(
            "too-few-net-new-nodes"
        ))
        self.assertNotIn("https://raw.githubusercontent.com/owner3/repo3/main/sub.txt", reasons)

    def test_empty_sources_list_can_take_first_source(self):
        self.config.write_text("sources: []\n", encoding="utf-8")
        report = self._run(self._args("--apply"), self._deps())
        self.assertTrue(report["written"])
        self.assertEqual(report["active_sources_before"], 0)
        self.assertEqual(len(report["accepted"]), 2)
        self.assertEqual(validate_sources(str(self.config)), [])

    def test_dry_run_writes_nothing(self):
        report = self._run(self._args(), self._deps())
        self.assertFalse(report["written"])
        self.assertEqual(len(report["accepted"]), 2)
        self.assertEqual(self.config.read_text(encoding="utf-8"), CONFIG_TEXT)
        self.assertFalse(self.log.exists())
        self.assertEqual(report["active_sources_after"], 2)

    def test_fetch_failure_rejects_candidate(self):
        report = self._run(self._args("--apply"), self._deps(fetch_ok=False))
        self.assertFalse(report["written"])
        self.assertEqual(report["accepted"], [])
        self.assertTrue(all(item["reason"].startswith("fetch-failed") for item in report["rejected"]))
        self.assertEqual(self.config.read_text(encoding="utf-8"), CONFIG_TEXT)

    def test_low_connectivity_rejects_candidate(self):
        report = self._run(self._args("--apply"), self._deps(passed=2))
        self.assertFalse(report["written"])
        self.assertEqual(report["accepted"], [])
        reasons = {item["reason"] for item in report["rejected"]}
        self.assertIn("low-connectivity:2/6", reasons)

    def test_capacity_stops_after_budget(self):
        entries = _bulk_sources(119)
        self.config.write_text("sources:\n" + entries, encoding="utf-8")
        report = self._run(self._args("--apply"), self._deps())
        self.assertEqual(len(report["accepted"]), 1)
        self.assertEqual(report["rejected"], [])
        self.assertEqual(report["active_sources_before"], 119)
        self.assertEqual(report["active_sources_after"], 120)

    def test_capacity_zero_skips_evaluation(self):
        entries = _bulk_sources(120)
        self.config.write_text("sources:\n" + entries, encoding="utf-8")
        report = self._run(self._args("--apply"), self._deps())
        self.assertEqual(report["accepted"], [])
        self.assertEqual(report["rejected"], [])
        self.assertEqual(report["written"], False)
        self.assertEqual(self.config.read_text(encoding="utf-8"), "sources:\n" + entries)

    def test_deadline_stops_evaluation(self):
        report = self._run(self._args("--apply", "--deadline-seconds", "-1"), self._deps())
        self.assertEqual(report["accepted"], [])
        self.assertEqual(report["rejected"], [])
        self.assertFalse(report["written"])

    def test_missing_pool_snapshot_aborts(self):
        self.pool.unlink()
        with self.assertRaises(DiscoveryError):
            self._run(self._args("--apply"), self._deps())

    def test_collect_candidates_skips_blocked_and_known(self):
        client = self._client()
        policy = DiscoveryPolicy()
        candidates, stats = collect_candidates(
            client,
            policy,
            NOW,
            {normalize_source_url("https://raw.githubusercontent.com/owner3/repo3/main/sub.txt")},
        )
        urls = [candidate.url for candidate in candidates]
        self.assertNotIn("https://raw.githubusercontent.com/owner3/repo3/main/sub.txt", urls)
        self.assertIn("https://raw.githubusercontent.com/owner2/repo2/main/all.txt", urls)
        self.assertEqual(stats["known-url"], 1)

    def test_evaluate_candidate_rejects_bad_url_before_fetch(self):
        calls: list[str] = []

        async def _fetch(url: str, timeout: int) -> tuple[bool, str, int]:
            calls.append(url)
            return True, _node_text(20), 0

        async def _test(nodes):
            return [True] * len(nodes)

        from tools.discover_new_sources import Candidate

        candidate = Candidate("http://example.com/a/b/main/sub.txt", "a/b", "sub.txt", "tree")
        evaluation = asyncio.run(
            evaluate_candidate(
                candidate,
                DiscoveryDeps(client=GitHubClient(transport=lambda url: (200, b"{}")), fetch_text=_fetch, test_nodes=_test),
                set(),
                DiscoveryPolicy(),
                5,
            )
        )
        self.assertTrue(str(evaluation.reason).startswith("url-not-https"))
        self.assertEqual(calls, [])

    def test_branch_with_slash_is_skipped(self):
        from collections import Counter

        from tools.discover_new_sources import _repo_candidates

        stats: Counter[str] = Counter()
        repo = RepoInfo("owner1/repo1", 10, False, False, NOW - timedelta(days=300), NOW, "feat/x")
        out = _repo_candidates(self._client(), repo, DiscoveryPolicy(), set(), stats, NOW, {})
        self.assertEqual(out, [])
        self.assertEqual(stats["branch-with-slash"], 1)

    def test_history_truncated_aborts_run(self):
        deps = self._deps()
        routes: list[tuple[str, Any]] = [
            (f"/repos/{self.repo}/commits?", [{"sha": f"h{index}"} for index in range(4)]),
            (f"/repos/{self.repo}/contents/config/sources.yaml", _base64_file(HISTORY_CONFIG_TEXT)),
        ]
        client = GitHubClient(transport=_transport(routes))
        args = self._args("--apply", "--history-commits", "2")
        with self.assertRaises(DiscoveryError):
            self._run(args, DiscoveryDeps(client=client, fetch_text=deps.fetch_text, test_nodes=deps.test_nodes))
        self.assertEqual(self.config.read_text(encoding="utf-8"), CONFIG_TEXT)

    def test_history_error_stops_reading_early(self):
        called: list[str] = []

        def _handler(url: str) -> tuple[int, bytes]:
            called.append(url)
            if "/commits?" in url:
                match = re.search(r"[?&]page=(\d+)", url)
                if match is None or int(match.group(1)) != 1:
                    return 200, b"[]"
                return 200, json.dumps([{"sha": f"h{index}"} for index in range(5)]).encode()
            return 500, b"boom"

        deps = self._deps()
        client = GitHubClient(transport=_handler)
        with self.assertRaises(DiscoveryError):
            self._run(self._args("--apply"), DiscoveryDeps(
                client=client, fetch_text=deps.fetch_text, test_nodes=deps.test_nodes
            ))
        contents_calls = [url for url in called if "/contents/config/sources.yaml" in url]
        self.assertEqual(len(contents_calls), 1)  # 第一次失败就停，不再逐条重试

    def test_readme_link_to_untrusted_repo_is_skipped(self):
        deps = self._deps()
        routes: list[tuple[str, Any]] = [
            (f"/repos/{self.repo}/commits?", [{"sha": "hist1"}]),
            (f"/repos/{self.repo}/contents/config/sources.yaml", _base64_file(CONFIG_TEXT)),
            ("/search/repositories", {"items": [_repo_payload("owner2/repo2")]}),
            ("/repos/owner2/repo2/git/trees/main", {"tree": [{"path": "README.md", "type": "blob", "size": 9000}]}),
            (
                "/repos/owner2/repo2/contents/README.md",
                _base64_file("sub: https://raw.githubusercontent.com/tiny/newrepo/main/all.txt\n"),
            ),
            (
                "=/repos/tiny/newrepo",
                {
                    "full_name": "tiny/newrepo",
                    "stargazers_count": 0,
                    "fork": False,
                    "archived": False,
                    "created_at": _api_time(NOW - timedelta(days=3)),
                    "pushed_at": _api_time(NOW),
                    "default_branch": "main",
                },
            ),
        ]
        client = GitHubClient(transport=_transport(routes))
        candidates, stats = collect_candidates(client, DiscoveryPolicy(), NOW, set())
        self.assertEqual(candidates, [])
        self.assertEqual(stats["readme-repo-young-unstarred"], 1)
        self.assertEqual(deps.client.errors, [])

    def test_verify_public_nodes_pins_ip_and_keeps_host(self):
        from tools.discover_new_sources import _verify_public_nodes

        nodes = parse_content(
            "\n".join([
                "vless://00000000-0000-0000-0000-000000000001@node.example:443"
                "?encryption=none&security=tls&sni=node.example&type=ws&path=%2Fws#a",
                "vless://00000000-0000-0000-0000-000000000002@node.example:8443"
                "?encryption=none&security=tls&type=ws&host=cdn.example.com&path=%2Fws#b",
            ])
        )

        async def _public(host: str, port: int, timeout: float) -> list[str]:
            return ["93.184.216.34"]

        async def _private(host: str, port: int, timeout: float) -> list[str]:
            return ["10.0.0.5"]

        async def _nothing(host: str, port: int, timeout: float) -> list[str]:
            return []

        verified, dropped = asyncio.run(_verify_public_nodes(nodes, limit=10, resolver=_public))
        self.assertEqual(dropped, 0)
        self.assertEqual([node.server for node in verified], ["93.184.216.34"] * 2)
        # 未显式设置 Host 的 WS 节点，钉 IP 后要保住原来的默认 Host
        self.assertEqual(verified[0].raw["transport"]["headers"]["Host"], "node.example:443")
        # 显式 Host 原样保留
        self.assertEqual(verified[1].raw["transport"]["headers"]["Host"], "cdn.example.com")
        self.assertEqual(verified[0].raw["tls"]["server_name"], "node.example")
        self.assertEqual(nodes[0].server, "node.example")  # 原始节点不被修改

        _, dropped_private = asyncio.run(_verify_public_nodes(nodes, limit=10, resolver=_private))
        self.assertEqual(dropped_private, 2)
        _, dropped_unresolved = asyncio.run(_verify_public_nodes(nodes, limit=10, resolver=_nothing))
        self.assertEqual(dropped_unresolved, 2)

    def test_verify_public_nodes_drops_unpinnable_no_tls_grpc_domain(self):
        from tools.discover_new_sources import _verify_public_nodes

        nodes = parse_content(
            "\n".join([
                "vless://00000000-0000-0000-0000-000000000001@grpc.example:8080"
                "?encryption=none&type=grpc&serviceName=svc#grpc-plain",
                "vless://00000000-0000-0000-0000-000000000002@93.184.216.34:8080"
                "?encryption=none&type=grpc&serviceName=svc#grpc-ip",
            ])
        )

        async def _public(host: str, port: int, timeout: float) -> list[str]:
            return ["93.184.216.34"]

        verified, dropped = asyncio.run(_verify_public_nodes(nodes, limit=10, resolver=_public))
        # 无 TLS gRPC 的 authority 取自拨号地址，无法保留域名同时钉 IP：域名节点必须剔除，IP 节点保留
        self.assertEqual(dropped, 1)
        self.assertEqual([node.server for node in verified], ["93.184.216.34"])

    def test_verify_public_nodes_prefers_ipv4(self):
        from tools.discover_new_sources import _verify_public_nodes

        node = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node.example:443?encryption=none&security=tls#a"
        )[0]

        async def _dual(host: str, port: int, timeout: float) -> list[str]:
            return ["2001:4860:4860::8888", "93.184.216.34"]

        verified, dropped = asyncio.run(_verify_public_nodes([node], limit=5, resolver=_dual))
        self.assertEqual(dropped, 0)
        self.assertEqual(verified[0].server, "93.184.216.34")

    def test_verify_public_nodes_checks_at_most_limit(self):
        from tools.discover_new_sources import _verify_public_nodes

        nodes = parse_content(_node_text(30, offset=4000))
        calls: list[str] = []

        async def _public(host: str, port: int, timeout: float) -> list[str]:
            calls.append(host)
            return [host]

        verified, dropped = asyncio.run(_verify_public_nodes(nodes, limit=7, resolver=_public))
        self.assertEqual(len(calls), 7)
        self.assertEqual(len(verified), 7)
        self.assertEqual(dropped, 0)

    def test_pin_fills_empty_tls_server_name(self):
        from core.tester import pin_node_to

        node = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node.example:443?encryption=none&security=tls#a"
        )[0]
        node.raw["tls"]["server_name"] = ""  # Clash 里 servername: "" 的等价形态
        pinned = pin_node_to(node, "93.184.216.34")
        self.assertEqual(pinned.server, "93.184.216.34")
        self.assertEqual(pinned.raw["tls"]["server_name"], "node.example")
        self.assertEqual(node.raw["tls"]["server_name"], "")  # 原节点不被修改

    def test_pin_respects_lowercase_ws_host_header(self):
        from core.tester import pin_node_to

        node = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node.example:443?encryption=none&security=tls&type=ws#a"
        )[0]
        node.raw["transport"]["headers"] = {"host": "cdn.example.com"}
        pinned = pin_node_to(node, "93.184.216.34")
        self.assertEqual(pinned.raw["transport"]["headers"], {"host": "cdn.example.com"})

    def test_pin_fills_h2_default_host_without_tls(self):
        from core.tester import pin_node_to

        node = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node.example:8080?encryption=none&type=http&path=%2Fh2#a"
        )[0]
        node.raw["transport"]["host"] = []
        pinned = pin_node_to(node, "93.184.216.34")
        self.assertEqual(pinned.raw["transport"]["host"], ["node.example"])

    def test_passed_flags_use_node_identity_not_fingerprint(self):
        from core.tester import TestResult
        from tools.discover_new_sources import passed_flags

        a = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node-a.example:443?encryption=none&security=tls&sni=a.example&type=ws&path=%2Fa#a"
        )[0]
        b = parse_content(
            "vless://00000000-0000-0000-0000-000000000001@node-b.example:443?encryption=none&security=tls&sni=b.example&type=ws&path=%2Fb#b"
        )[0]
        # 钉到同一个 IP 后两个节点指纹重合，但只有 a 真的测通
        a.server = b.server = "93.184.216.34"
        self.assertEqual(a.fingerprint(), b.fingerprint())
        results = [TestResult(node=a, success=True), TestResult(node=b, success=False)]
        self.assertEqual(passed_flags([a, b], results), [True, False])

    def test_load_pool_fingerprints_enforces_gate_input(self):
        self.assertEqual(len(load_pool_fingerprints([self.pool])), 8)
        self.assertEqual(load_pool_fingerprints([self.work / "missing.urls"]), set())

    def test_pool_chunks_cover_whole_snapshot(self):
        from tools.discover_new_sources import POOL_CHUNK_CHARS, _split_lines

        text = _node_text(40, offset=900)
        chunks = list(_split_lines(text, 400))
        self.assertGreater(len(chunks), 1)
        self.assertEqual("".join(chunks), text)
        self.assertTrue(all(len(chunk) <= 400 for chunk in chunks))
        self.assertEqual(len(load_pool_fingerprints([self.pool])), 8)
        self.assertGreater(POOL_CHUNK_CHARS, 0)

    def test_readme_candidate_named_after_target_owner(self):
        from tools.discover_new_sources import _url_leaf, _url_repo

        self.assertEqual(_url_repo("https://raw.githubusercontent.com/other-owner/repo9/main/all.txt"), "other-owner/repo9")
        # owner 恰好叫 gh 时仍是 raw 格式，不能当 jsDelivr 的 /gh/ 前缀
        self.assertEqual(_url_repo("https://raw.githubusercontent.com/gh/goodrepo/main/sub.txt"), "gh/goodrepo")
        self.assertEqual(_url_repo("https://cdn.jsdelivr.net/gh/someone/repo@main/sub.yaml"), "someone/repo")
        self.assertIsNone(_url_repo("https://cdn.jsdelivr.net/npm/pkg@1.0/file.txt"))  # 非 gh 命名空间
        self.assertIsNone(_url_repo("https://gist.githubusercontent.com/gistuser/abc/raw/sub.txt"))
        self.assertEqual(_url_leaf("https://raw.githubusercontent.com/o/r/main/all.txt"), "all.txt")

    def test_history_failure_aborts_run(self):
        deps = self._deps()
        routes: list[tuple[str, Any]] = [
            (f"/repos/{self.repo}/commits?", [{"sha": "hist1"}]),
            (f"/repos/{self.repo}/contents/config/sources.yaml", None),  # None -> 500
        ]
        broken = GitHubClient(transport=_transport(routes, default_status=500))
        with self.assertRaises(DiscoveryError):
            self._run(self._args("--apply"), DiscoveryDeps(
                client=broken, fetch_text=deps.fetch_text, test_nodes=deps.test_nodes
            ))
        self.assertEqual(self.config.read_text(encoding="utf-8"), CONFIG_TEXT)

    def test_history_commit_without_config_is_tolerated(self):
        deps = self._deps()
        routes: list[tuple[str, Any]] = [
            (f"/repos/{self.repo}/commits?", [{"sha": "hist-missing"}]),
            ("/search/repositories", lambda url: {"items": [_repo_payload("owner1/repo1")]}),
            ("/repos/owner1/repo1/git/trees/main", {"tree": [{"path": "sub.txt", "type": "blob", "size": 9000}]}),
        ]
        client = GitHubClient(transport=_transport(routes))  # config/sources.yaml -> 404
        report = self._run(
            self._args("--apply"),
            DiscoveryDeps(client=client, fetch_text=deps.fetch_text, test_nodes=deps.test_nodes),
        )
        self.assertTrue(report["written"])

    def test_domain_resolving_to_loopback_is_not_tested(self):
        localhost_nodes = "\n".join(
            f"vless://00000000-0000-0000-0000-{index:012d}@localhost:443?encryption=none&security=tls#l{index}"
            for index in range(15)
        )
        tested: list[int] = []

        async def _fetch(url: str, timeout: int) -> tuple[bool, str, int]:
            return True, localhost_nodes, len(localhost_nodes)

        async def _test(nodes) -> list[bool]:
            tested.append(len(nodes))
            return [True] * len(nodes)

        from tools.discover_new_sources import Candidate

        evaluation = asyncio.run(
            evaluate_candidate(
                Candidate("https://raw.githubusercontent.com/o/r/main/sub.txt", "o/r", "sub.txt", "tree"),
                DiscoveryDeps(client=GitHubClient(transport=lambda url: (200, b"{}")), fetch_text=_fetch, test_nodes=_test),
                set(),
                DiscoveryPolicy(),
                5,
            )
        )
        self.assertEqual(tested, [])  # 解析到 127.0.0.1，不送测
        self.assertEqual(evaluation.reason, "too-few-verified-new-nodes:0<10")
        self.assertEqual(evaluation.sample_size, 0)
        self.assertEqual(evaluation.ssrf_blocked, 15)

    def test_mixed_private_and_public_new_nodes_cannot_pass_net_new_gate(self):
        # 3 个公网 + 12 个解析到回环的域名：安全净新增只有 3，不能靠缩水分母过关
        text = (
            "\n".join(
                f"vless://00000000-0000-0000-0000-{index:012d}@localhost:443?encryption=none&security=tls#l{index}"
                for index in range(12)
            )
            + "\n"
            + _node_text(3, offset=6000)
        )
        tested: list[int] = []

        async def _fetch(url: str, timeout: int) -> tuple[bool, str, int]:
            return True, text, len(text)

        async def _test(nodes) -> list[bool]:
            tested.append(len(nodes))
            return [True] * len(nodes)

        from tools.discover_new_sources import Candidate

        evaluation = asyncio.run(
            evaluate_candidate(
                Candidate("https://raw.githubusercontent.com/o/r/main/sub.txt", "o/r", "sub.txt", "tree"),
                DiscoveryDeps(client=GitHubClient(transport=lambda url: (200, b"{}")), fetch_text=_fetch, test_nodes=_test),
                set(),
                DiscoveryPolicy(),
                5,
            )
        )
        self.assertEqual(tested, [])
        self.assertEqual(evaluation.new_nodes, 15)
        self.assertEqual(evaluation.verified_new, 3)
        assert evaluation.reason is not None
        self.assertTrue(evaluation.reason.startswith("too-few-verified-new-nodes:3<10"))


if __name__ == "__main__":
    unittest.main()
