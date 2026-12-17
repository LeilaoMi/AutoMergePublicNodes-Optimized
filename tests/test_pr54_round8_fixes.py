"""PR #54 第八轮 CodeRabbit 9 条意见的回归测试（先红后绿）。

- R8-1 `normalize_source_url`：IPv6 主机重建时保留方括号，不同端点不能撞成同一个查重键
- R8-2 `assess_nodes`：「15 个有效节点」按剔除私网后的节点数算（与模块文档一致）
- R8-3 `_sources_block_layout`：续行缩进不再从既有行推断，块标量/嵌套列表都带不偏
- R8-4 `list_file_commits`：无效页或无效条目必须报错中止，不能当成「历史读完了」
- R8-5 `_repo_candidates`：README 链接先过已配置/信誉门槛，再占候选名额
- R8-6 `write_apply_outputs`：写入前重读配置，评估期间的人工修改不能被覆盖
- R8-7 `main`：发现中止时也留一份失败报告（退出码仍非零）
- R8-8 发现日志的活跃源计数标注为发现时快照
- R8-9 活跃源上限的工作流断言只认 check_active_sources 分支
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.discovery import (
    DiscoveryError,
    DiscoveryPolicy,
    GitHubClient,
    RepoInfo,
    TreeFile,
    append_source_entries,
    assess_nodes,
    normalize_source_url,
)
from tools.discover_new_sources import _repo_candidates, write_apply_outputs
from tools.validate_config import validate_sources

ROOT = Path(__file__).resolve().parents[1]
NOW = datetime(2026, 12, 17, tzinfo=UTC)
POLICY = DiscoveryPolicy()

ENTRY = {
    "url": "https://raw.githubusercontent.com/new/one/main/sub.txt",
    "name": "new-one",
    "kind": "url",
    "discovered": "2026-12-21",
}


def _validate(text: str) -> list[str]:
    tmp = Path(tempfile.mkdtemp())
    try:
        (tmp / "sources.yaml").write_text(text, encoding="utf-8")
        return validate_sources(str(tmp / "sources.yaml"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _node(host: str, index: int) -> str:
    return (
        f"vless://00000000-0000-0000-0000-{index:012d}@{host}:443"
        f"?encryption=none&security=tls&sni=example.com#n{index}"
    )


class R8_1IPv6IdentityTests(unittest.TestCase):
    def test_explicit_port_and_host_port_do_not_collide(self) -> None:
        with_port = "https://[2001:db8::1]:1234/sub.txt"
        host_port = "https://[2001:db8::1:1234]/sub.txt"
        self.assertNotEqual(normalize_source_url(with_port), normalize_source_url(host_port))

    def test_ipv6_key_keeps_brackets(self) -> None:
        self.assertEqual(
            normalize_source_url("https://[2001:db8::1]:8443/sub.txt"),
            "https://[2001:db8::1]:8443/sub.txt",
        )

    def test_ipv6_default_https_port_still_folds(self) -> None:
        self.assertEqual(
            normalize_source_url("https://[2001:db8::1]:443/sub.txt"),
            normalize_source_url("https://[2001:db8::1]/sub.txt"),
        )

    def test_validate_config_does_not_flag_two_ipv6_endpoints(self) -> None:
        text = (
            "sources:\n"
            "- url: https://[2001:db8::1]:1234/sub.txt\n  name: a\n  kind: url\n"
            "- url: https://[2001:db8::1:1234]/sub.txt\n  name: b\n  kind: url\n"
        )
        self.assertEqual(_validate(text), [])

    def test_ipv4_and_hostname_unchanged(self) -> None:
        self.assertEqual(
            normalize_source_url("https://raw.githubusercontent.com:443/a/b/main/sub.txt"),
            "https://raw.githubusercontent.com/a/b/main/sub.txt",
        )
        self.assertEqual(
            normalize_source_url("https://raw.githubusercontent.com:8443/a/b/main/sub.txt"),
            "https://raw.githubusercontent.com:8443/a/b/main/sub.txt",
        )


class R8_2ParsedNodeGateTests(unittest.TestCase):
    def test_private_nodes_do_not_count_toward_the_15_node_gate(self) -> None:
        text = "\n".join([_node("8.8.8.8", index) for index in range(10)] + [_node("127.0.0.1", 100 + index) for index in range(5)])
        reason, assessment = assess_nodes(text, set(), POLICY)
        self.assertEqual(assessment.parsed, 15)
        self.assertEqual(assessment.ssrf_blocked, 5)
        self.assertEqual(reason, "too-few-nodes:10<15")

    def test_public_only_subscription_of_same_size_still_rejected(self) -> None:
        text = "\n".join(_node("8.8.8.8", index) for index in range(10))
        reason, _ = assess_nodes(text, set(), POLICY)
        self.assertEqual(reason, "too-few-nodes:10<15")

    def test_15_public_nodes_still_pass_the_node_gate(self) -> None:
        text = "\n".join(_node("8.8.8.8", index) for index in range(15))
        reason, assessment = assess_nodes(text, set(), POLICY)
        self.assertIsNone(reason)
        self.assertEqual(assessment.parsed, 15)


class R8_3ContinuationIndentTests(unittest.TestCase):
    def _append(self, original: str) -> tuple[str, list[str]]:
        return append_source_entries(original, [ENTRY]), _validate(append_source_entries(original, [ENTRY]))

    def test_block_scalar_url_does_not_shift_continuation(self) -> None:
        original = (
            "sources:\n"
            "- url: >-\n"
            "    https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a-sub\n"
        )
        appended, errors = self._append(original)
        self.assertEqual(errors, [])
        self.assertIn(
            "- url: https://raw.githubusercontent.com/new/one/main/sub.txt\n  name: new-one\n",
            appended,
        )

    def test_nested_list_entry_still_uses_two_spaces(self) -> None:
        original = (
            "sources:\n"
            "- ignore_protocols:\n"
            "    - ssr\n"
            "  url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
        )
        appended, errors = self._append(original)
        self.assertEqual(errors, [])
        self.assertIn(
            "- url: https://raw.githubusercontent.com/new/one/main/sub.txt\n  name: new-one\n",
            appended,
        )

    def test_two_space_indentation_keeps_four_space_continuation(self) -> None:
        original = (
            "sources:\n"
            "  - url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "    name: a-sub\n"
        )
        appended, errors = self._append(original)
        self.assertEqual(errors, [])
        self.assertIn(
            "  - url: https://raw.githubusercontent.com/new/one/main/sub.txt\n    name: new-one\n",
            appended,
        )


def _paged(pages: list[Any], calls: list[str] | None = None) -> Any:
    def handler(url: str) -> tuple[int, bytes]:
        import re

        if calls is not None:
            calls.append(url)
        match = re.search(r"[?&]page=(\d+)", url)
        index = int(match.group(1)) if match else 1
        body = pages[index - 1] if 1 <= index <= len(pages) else []
        return 200, json.dumps(body).encode("utf-8")

    return handler


class R8_4CommitPageStructureTests(unittest.TestCase):
    def test_non_list_page_is_an_error_not_end_of_history(self) -> None:
        pages = [[{"sha": f"s{index}"} for index in range(100)], {"message": "unexpected"}]
        client = GitHubClient(transport=_paged(pages))
        history = client.list_file_commits("o/r", "config/sources.yaml", limit=300)
        self.assertTrue(history.truncated)
        self.assertTrue(client.errors)

    def test_invalid_item_is_an_error_not_silently_skipped(self) -> None:
        client = GitHubClient(transport=_paged([[{"sha": "ok"}, {"nope": 1}]]))
        history = client.list_file_commits("o/r", "config/sources.yaml", limit=300)
        self.assertTrue(history.truncated)
        self.assertTrue(client.errors)

    def test_empty_page_still_ends_history(self) -> None:
        calls: list[str] = []
        client = GitHubClient(transport=_paged([[{"sha": "only"}], []], calls))
        history = client.list_file_commits("o/r", "config/sources.yaml", limit=300)
        self.assertFalse(history.truncated)
        self.assertEqual(history.shas, ["only"])
        self.assertEqual(client.errors, [])
        # 第一页只有 1 条（非空短页）也必须继续翻到第 2 页确认历史结束
        self.assertEqual(len(calls), 2)
        self.assertIn("page=2", calls[1])

    def test_prepare_context_reports_history_list_error_as_such(self) -> None:
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        (work / "config").mkdir()
        (work / "output").mkdir()
        (work / "config/sources.yaml").write_text(
            "sources:\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n  name: a\n  kind: url\n",
            encoding="utf-8",
        )

        def handler(url: str) -> tuple[int, bytes]:
            if "/commits?" in url:
                return 200, json.dumps({"message": "unexpected"}).encode("utf-8")
            return 404, b'{"message":"Not Found"}'

        from tools.discover_new_sources import prepare_context

        cwd = os.getcwd()
        os.chdir(work)
        self.addCleanup(os.chdir, cwd)
        with self.assertRaises(DiscoveryError) as ctx:
            prepare_context(GitHubClient(transport=handler), repo="o/r", repo_config_path="config/sources.yaml", history_commits=10)
        self.assertIn("历史提交列表", str(ctx.exception))


class _ReadmeClient:
    def __init__(self, readme: str) -> None:
        self.readme = readme

    def list_tree(self, full_name: str, ref: str) -> list[TreeFile]:
        return [TreeFile("README.md", 9000)]

    def file_text(self, full_name: str, path: str, ref: str) -> str | None:
        return self.readme

    def get_repo(self, full_name: str) -> RepoInfo | None:
        return RepoInfo(full_name, 10, False, False, NOW - timedelta(days=300), NOW, "main")


class R8_5ReadmeQuotaTests(unittest.TestCase):
    def test_known_links_do_not_consume_readme_quota(self) -> None:
        repo = RepoInfo("owner1/repo1", 10, False, False, NOW - timedelta(days=300), NOW, "main")
        readme = (
            "a: https://raw.githubusercontent.com/known/one/main/sub.txt\n"
            "b: https://raw.githubusercontent.com/known/two/main/sub.txt\n"
            "c: https://raw.githubusercontent.com/owner1/repo1/main/all.txt\n"
        )
        seen = {
            normalize_source_url("https://raw.githubusercontent.com/known/one/main/sub.txt"),
            normalize_source_url("https://raw.githubusercontent.com/known/two/main/sub.txt"),
        }
        stats: Counter[str] = Counter()
        out = _repo_candidates(
            _ReadmeClient(readme), repo, DiscoveryPolicy(), seen, stats, NOW,  # type: ignore[arg-type]
            {"owner1/repo1": repo, "known/one": repo, "known/two": repo},
        )
        self.assertEqual(
            [candidate.url for candidate in out],
            ["https://raw.githubusercontent.com/owner1/repo1/main/all.txt"],
        )

    def test_scan_stays_bounded(self) -> None:
        # 扫描上限仍在：一堆合格链接不会换来无上限的 get_repo 请求，名额照旧是 2
        repo = RepoInfo("owner1/repo1", 10, False, False, NOW - timedelta(days=300), NOW, "main")
        lines = [
            f"x{index}: https://raw.githubusercontent.com/known/{index}/main/sub.txt"
            for index in range(40)
        ]
        stats: Counter[str] = Counter()
        out = _repo_candidates(
            _ReadmeClient("\n".join(lines)), repo, DiscoveryPolicy(), set(), stats, NOW,  # type: ignore[arg-type]
            {"owner1/repo1": repo},
        )
        self.assertLessEqual(stats["readme-links-scanned"], 10)
        self.assertEqual(len(out), 2)


class R8_6ApplyOverwriteTests(unittest.TestCase):
    def test_manual_edit_during_evaluation_aborts_write(self) -> None:
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        config = work / "config/sources.yaml"
        config.parent.mkdir()
        original = "sources:\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n  name: a\n  kind: url\n"
        config.write_text(original, encoding="utf-8")
        new_text = append_source_entries(original, [ENTRY])
        edited = original.replace("  kind: url\n", "  kind: url\n  enabled: false\n")
        config.write_text(edited, encoding="utf-8")
        with self.assertRaises(DiscoveryError):
            write_apply_outputs(config, original, new_text, work / "output/log.json", {"discovered": "2026-12-21"})
        self.assertEqual(config.read_text(encoding="utf-8"), edited)

    def test_unchanged_config_still_writes(self) -> None:
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        config = work / "config/sources.yaml"
        config.parent.mkdir()
        original = "sources:\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n  name: a\n  kind: url\n"
        config.write_text(original, encoding="utf-8")
        new_text = append_source_entries(original, [ENTRY])
        write_apply_outputs(config, original, new_text, work / "output/log.json", {"discovered": "2026-12-21"})
        self.assertEqual(config.read_text(encoding="utf-8"), new_text)


class R8_7FailureReportTests(unittest.TestCase):
    def test_aborted_run_writes_failure_report(self) -> None:
        # 用本地错误（--history-commits 0）触发中止：不发任何 GitHub 请求，测试不依赖网络
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        (work / "config").mkdir()
        (work / "config/sources.yaml").write_text(
            "sources:\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n  name: a\n  kind: url\n",
            encoding="utf-8",
        )
        result = subprocess.run(
            [
                sys.executable,
                str(ROOT / "tools/discover_new_sources.py"),
                "--history-commits",
                "0",
            ],
            capture_output=True,
            text=True,
            cwd=work,
            timeout=180,
        )
        self.assertEqual(result.returncode, 1)
        report = work / "output/source_discovery_report.json"
        self.assertTrue(report.exists(), result.stderr[-500:])
        payload = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(payload["status"], "error")
        self.assertTrue(payload["error"])


class R8_8SnapshotCountTests(unittest.TestCase):
    def test_log_marks_active_sources_as_snapshot(self) -> None:
        from tools.discover_new_sources import DiscoveryContext, build_log_record

        context = DiscoveryContext(
            config_path=Path("config/sources.yaml"),
            config_text="sources: []\n",
            entries=[],
            active_sources=118,
            blocked_urls=set(),
            current_urls=set(),
            disabled_urls=set(),
            historical_removed=set(),
            pool_fingerprints=set(),
            pool_paths=[],
        )
        record = build_log_record(
            today=NOW.date(),
            accepted=[],
            evaluations=[],
            context=context,
            stats=Counter(),
            dry_run=False,
            duration=1.0,
        )
        self.assertTrue(record["active_sources_counts_are_snapshot"])
        self.assertEqual(record["active_sources_after"], 118)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("快照", readme)


class R8_9WorkflowAssertionTests(unittest.TestCase):
    def test_assertion_targets_check_active_sources_branch(self) -> None:
        workflow = (ROOT / ".github/workflows/discover-sources.yml").read_text(encoding="utf-8")
        loop_start = workflow.index("for attempt in 1 2 3 4 5")
        push = workflow.index('git push origin "HEAD:$DEFAULT_BRANCH"', loop_start)
        branch = workflow[loop_start:push]
        start = branch.index("if ! check_active_sources")
        block = branch[start:]
        block = block[: block.index("fi")]
        self.assertIn("exit 1", block)


if __name__ == "__main__":
    unittest.main()
