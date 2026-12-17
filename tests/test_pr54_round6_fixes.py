"""PR #54 第六轮 CodeRabbit 意见（I1/I2/I3/A2/A3）回归测试（先红后绿）。

- I1：`sources:` 带 YAML 注释时追加仍得到合法且缩进一致的配置
- I2：`_url_repo()` 归一化主机尾点
- I3：rebase 后推送前复核活跃源上限
- A2：历史版本内容解码失败必须 fail-closed，不再静默当成"无记录"
- A3：历史分页上限与 `--history-commits` 完全一致
"""
from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.discovery import (
    DiscoveryError,
    GitHubClient,
    append_source_entries,
    url_rejection_reason,
)
from tools.discover_new_sources import _url_repo, _verify_appended, prepare_context
from tools.validate_config import validate_sources

ROOT = Path(__file__).resolve().parents[1]

ENTRY = {
    "url": "https://raw.githubusercontent.com/new/one/main/sub.txt",
    "name": "new-one",
    "kind": "url",
    "discovered": "2026-12-21",
}


def _base64_file(payload: bytes) -> dict[str, Any]:
    return {"encoding": "base64", "content": base64.b64encode(payload).decode("ascii")}


def _page_commits(url: str, body: Any) -> Any:
    """静态 /commits? 响应按 per_page/page 切片，模拟真实 GitHub 分页（短页后接空页）。"""
    if not isinstance(body, list) or "/commits?" not in url:
        return body
    from urllib.parse import parse_qs, urlsplit

    query = parse_qs(urlsplit(url).query)
    page = int(query.get("page", ["1"])[0])
    per_page = int(query.get("per_page", ["100"])[0])
    if page == 1:
        return body[:per_page]
    # 满页视为还有下一页（继续返回同一满页），短页之后给空页模拟真实末页
    return body[:per_page] if len(body) >= per_page else []


def _transport(routes: list[tuple[str, Any]], calls: list[str] | None = None) -> Any:
    """按前缀匹配的假 transport；payload 可以是值或 url -> 值的函数。"""

    def _handler(url: str) -> tuple[int, bytes]:
        if calls is not None:
            calls.append(url)
        for prefix, payload in routes:
            if prefix not in url:
                continue
            body = payload(url) if callable(payload) else payload
            if body is None:
                return 404, b'{"message":"Not Found"}'
            return 200, json.dumps(_page_commits(url, body)).encode("utf-8")
        return 404, b'{"message":"Not Found"}'

    return _handler


def _paged_transport(pages: list[list[dict[str, str]]], calls: list[str] | None = None) -> Any:
    """按 URL 里的 page=N 返回对应页，模拟 GitHub 分页。"""

    def _handler(url: str) -> tuple[int, bytes]:
        if calls is not None:
            calls.append(url)
        match = re.search(r"[?&]page=(\d+)", url)
        index = int(match.group(1)) if match else 1
        body = pages[index - 1] if 1 <= index <= len(pages) else []
        return 200, json.dumps(body).encode("utf-8")

    return _handler


def commits(count: int) -> list[dict[str, str]]:
    return [{"sha": f"sha{index}"} for index in range(count)]


def _append_and_validate(config_text: str) -> tuple[str, list[str]]:
    """走一遍写盘路径：append → 落临时文件 → validate_config。"""
    appended = append_source_entries(config_text, [ENTRY])
    tmp_dir = Path(tempfile.mkdtemp())
    try:
        target = tmp_dir / "sources.yaml"
        target.write_text(appended, encoding="utf-8")
        return appended, validate_sources(str(target))
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


class I1CommentAwareAppendTests(unittest.TestCase):
    """I1：`sources:` 里带注释时追加必须仍得到合法 YAML，并沿用既有缩进。"""

    def _assert_valid_and_single_append(self, appended: str, errors: list[str]) -> None:
        self.assertEqual(errors, [])
        from core.discovery import load_sources_entries

        entries = load_sources_entries(appended)
        self.assertEqual(entries[-1]["url"], ENTRY["url"])
        self.assertEqual([entry["url"] for entry in entries].count(ENTRY["url"]), 1)

    def test_appends_under_leading_comment_in_zero_indent_list(self) -> None:
        original = (
            "sources:\n"
            "# 订阅源按 discovered 日期追加，请勿手工调整顺序\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a-sub\n"
            "  kind: url\n"
        )
        appended, errors = _append_and_validate(original)
        self._assert_valid_and_single_append(appended, errors)
        # 既有条目与新增条目缩进一致（零缩进）
        self.assertIn("- url: https://raw.githubusercontent.com/new/one/main/sub.txt\n  name: new-one\n", appended)
        self.assertIn("# 订阅源按 discovered 日期追加，请勿手工调整顺序\n", appended)
        self.assertLess(appended.index("# 订阅源"), appended.index("- url: https://raw.githubusercontent.com/a/b"))

    def test_appends_when_key_line_carries_a_comment(self) -> None:
        original = "sources:  # subscriptions\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n  name: a-sub\n  kind: url\n"
        appended, errors = _append_and_validate(original)
        self._assert_valid_and_single_append(appended, errors)
        self.assertTrue(appended.startswith("sources:  # subscriptions\n"))
        self.assertIn("- url: https://raw.githubusercontent.com/new/one/main/sub.txt\n", appended)

    def test_expands_inline_empty_list_with_comment(self) -> None:
        appended, errors = _append_and_validate("sources: []  # subscriptions\n")
        self._assert_valid_and_single_append(appended, errors)
        self.assertIn("# subscriptions", appended)
        self.assertNotIn("[]", appended.split("\n", 1)[0])

    def test_appends_after_interleaved_comment_between_items(self) -> None:
        original = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a-sub\n"
            "  kind: url\n"
            "# 这条是手工补的\n"
            "- url: https://raw.githubusercontent.com/c/d/main/sub.txt\n"
            "  name: c-sub\n"
            "  kind: url\n"
        )
        appended, errors = _append_and_validate(original)
        self._assert_valid_and_single_append(appended, errors)
        from core.discovery import load_sources_entries

        self.assertEqual(
            [entry["url"] for entry in load_sources_entries(appended)],
            [
                "https://raw.githubusercontent.com/a/b/main/sub.txt",
                "https://raw.githubusercontent.com/c/d/main/sub.txt",
                ENTRY["url"],
            ],
        )

    def test_keeps_trailing_comment_before_next_key(self) -> None:
        original = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a-sub\n"
            "  kind: url\n"
            "\n"
            "# 下面是过滤规则\n"
            "mode: block\n"
        )
        appended, errors = _append_and_validate(original)
        self._assert_valid_and_single_append(appended, errors)
        # 新条目必须在下一段注释之前，不能插到下一段的注释后面
        self.assertLess(appended.index(ENTRY["url"]), appended.index("# 下面是过滤规则"))

    def test_appends_into_empty_block_with_only_comments(self) -> None:
        appended, errors = _append_and_validate("sources:\n# 还没有源\n")
        self._assert_valid_and_single_append(appended, errors)
        self.assertIn("- url: https://raw.githubusercontent.com/new/one/main/sub.txt\n", appended)

    def test_reuses_two_space_indent_when_comments_present(self) -> None:
        original = (
            "sources:\n"
            "  # 两空格缩进的写法也要支持\n"
            "  - url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "    name: a-sub\n"
            "    kind: url\n"
        )
        appended, errors = _append_and_validate(original)
        self._assert_valid_and_single_append(appended, errors)
        self.assertIn(
            "  - url: https://raw.githubusercontent.com/new/one/main/sub.txt\n    name: new-one\n    kind: url\n",
            appended,
        )

    def test_non_empty_flow_list_still_rejected(self) -> None:
        original = "sources: [{url: https://raw.githubusercontent.com/a/b/main/sub.txt}]\n"
        with self.assertRaises(DiscoveryError):
            append_source_entries(original, [ENTRY])

    def test_verify_appended_accepts_comment_heavy_result(self) -> None:
        original = (
            "sources:\n"
            "# 注释\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a-sub\n"
            "  kind: url\n"
        )
        appended = append_source_entries(original, [ENTRY])
        _verify_appended(appended, [ENTRY])


class I2HostNormalizationTests(unittest.TestCase):
    """I2：`_url_repo()` 必须与 `url_rejection_reason` 用同一套主机归一化。"""

    def test_trailing_dot_jsdelivr_resolves_gh_repo(self) -> None:
        url = "https://cdn.jsdelivr.net./gh/owner/repo@main/sub.txt"
        self.assertIsNone(url_rejection_reason(url))
        self.assertEqual(_url_repo(url), "owner/repo")

    def test_trailing_dot_jsdelivr_non_gh_namespace(self) -> None:
        url = "https://cdn.jsdelivr.net./npm/package@1.0/dist/list.txt"
        self.assertIsNone(url_rejection_reason(url))
        self.assertIsNone(_url_repo(url))

    def test_trailing_dot_raw_githubusercontent_resolves_repo(self) -> None:
        url = "https://raw.githubusercontent.com./owner/repo/main/sub.txt"
        self.assertIsNone(url_rejection_reason(url))
        self.assertEqual(_url_repo(url), "owner/repo")

    def test_trailing_dot_gist_is_still_not_a_repo(self) -> None:
        url = "https://gist.githubusercontent.com./user/abc/raw/sub.txt"
        self.assertIsNone(_url_repo(url))

    def test_upper_case_host_still_matches(self) -> None:
        self.assertEqual(_url_repo("https://CDN.JSDELIVR.NET/gh/Owner/Repo@main/sub.txt"), "Owner/Repo")


class I3ActiveSourceLimitCheckTests(unittest.TestCase):
    """I3：rebase 之后、push 之前复核活跃源上限 120。"""

    def _run_tool(self, config_text: str, *extra: str) -> subprocess.CompletedProcess[str]:
        # 工具只按固定相对路径读仓库内的 config/sources.yaml，单测把临时目录当成仓库根
        tmp_root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp_root, ignore_errors=True)
        (tmp_root / "config").mkdir()
        (tmp_root / "config/sources.yaml").write_text(config_text, encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(ROOT / "tools/check_active_sources.py"), *extra],
            capture_output=True,
            text=True,
            cwd=tmp_root,
            check=False,
        )

    @staticmethod
    def _sources(count: int, *, disabled: int = 0) -> str:
        lines = ["sources:\n"]
        for index in range(count):
            lines.append(f"- url: https://raw.githubusercontent.com/bulk/{index}/main/sub.txt\n  name: bulk-{index}\n  kind: url\n")
        for index in range(disabled):
            lines.append(
                f"- url: https://raw.githubusercontent.com/off/{index}/main/sub.txt\n"
                f"  name: off-{index}\n"
                "  kind: url\n"
                "  enabled: false\n"
            )
        return "".join(lines)

    def test_exactly_at_limit_passes(self) -> None:
        result = self._run_tool(self._sources(120))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("120", result.stdout)

    def test_over_limit_fails_with_actionable_error(self) -> None:
        result = self._run_tool(self._sources(121))
        self.assertEqual(result.returncode, 1)
        self.assertIn("121", result.stderr)
        self.assertIn("120", result.stderr)

    def test_disabled_sources_do_not_count(self) -> None:
        result = self._run_tool(self._sources(120, disabled=5))
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_unparsable_config_fails_closed(self) -> None:
        result = self._run_tool("sources: [\n")
        self.assertEqual(result.returncode, 1)

    def test_missing_config_fails_closed(self) -> None:
        tmp_root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp_root, ignore_errors=True)
        result = subprocess.run(
            [sys.executable, str(ROOT / "tools/check_active_sources.py")],
            capture_output=True,
            text=True,
            cwd=tmp_root,
            check=False,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("config/sources.yaml", result.stderr)

    def test_limit_override(self) -> None:
        result = self._run_tool(self._sources(121), "--max-active-sources", "121")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_workflow_checks_active_limit_before_push(self) -> None:
        workflow = (ROOT / ".github/workflows/discover-sources.yml").read_text(encoding="utf-8")
        self.assertIn("tools/check_active_sources.py", workflow)
        # 工具只读仓库内的固定路径：workflow 不该再传 --sources
        self.assertNotIn("check_active_sources.py --sources", workflow)
        loop_start = workflow.index("for attempt in 1 2 3 4 5")
        push = workflow.index('git push origin "HEAD:$DEFAULT_BRANCH"', loop_start)
        rebase_branch = workflow[loop_start:push]
        self.assertIn("check_active_sources", rebase_branch)
        self.assertIn("validate_config", rebase_branch)
        self.assertLess(rebase_branch.index("validate_config"), rebase_branch.index("check_active_sources"))
        # 超限必须中止本轮推送，而不是继续 push；断言只认 check_active_sources 那个分支，
        # 否则前面 validate_config 分支的 exit 1 也能让断言通过
        check_start = rebase_branch.index("if ! check_active_sources")
        check_block = rebase_branch[check_start:]
        check_block = check_block[: check_block.index("fi")]
        self.assertIn("exit 1", check_block)


class A2StrictFileTextTests(unittest.TestCase):
    """A2：历史版本内容解码必须 fail-closed。"""

    def test_empty_content_raises(self) -> None:
        payload = {"encoding": "base64", "content": ""}
        client = GitHubClient(transport=_transport([("/contents/", payload)]))
        with self.assertRaises(DiscoveryError):
            client.file_text("owner/repo", "config/sources.yaml", "sha")

    def test_invalid_base64_raises(self) -> None:
        payload = {"encoding": "base64", "content": "!!!!@@@###"}
        client = GitHubClient(transport=_transport([("/contents/", payload)]))
        with self.assertRaises(DiscoveryError):
            client.file_text("owner/repo", "config/sources.yaml", "sha")

    def test_invalid_utf8_raises(self) -> None:
        payload = _base64_file(b"sources:\n- url: https://a/\xff\xfe\n")
        client = GitHubClient(transport=_transport([("/contents/", payload)]))
        with self.assertRaises(DiscoveryError):
            client.file_text("owner/repo", "config/sources.yaml", "sha")

    def test_non_base64_encoding_raises(self) -> None:
        client = GitHubClient(transport=_transport([("/contents/", {"encoding": "none", "content": ""})]))
        with self.assertRaises(DiscoveryError):
            client.file_text("owner/repo", "config/sources.yaml", "sha")

    def test_missing_content_field_raises(self) -> None:
        client = GitHubClient(transport=_transport([("/contents/", {"encoding": "base64"})]))
        with self.assertRaises(DiscoveryError):
            client.file_text("owner/repo", "config/sources.yaml", "sha")

    def test_wrapped_base64_from_github_decodes(self) -> None:
        # GitHub contents API 每 60 字符插一个换行，严格解码必须先去掉空白。
        # payload 必须编码后超过 60 字符，否则根本不会折行，测试也就测不到空白清理。
        payload = ("sources:\n" + "".join(f"- url: https://raw.githubusercontent.com/a/b/main/x{index}.txt\n" for index in range(5)))
        raw = base64.b64encode(payload.encode("utf-8")).decode("ascii")
        self.assertGreater(len(raw), 60)
        wrapped = "\n".join(raw[index:index + 60] for index in range(0, len(raw), 60))
        self.assertIn("\n", wrapped)
        client = GitHubClient(transport=_transport([("/contents/", {"encoding": "base64", "content": wrapped})]))
        self.assertEqual(client.file_text("owner/repo", "config/sources.yaml", "sha"), payload)

    def test_absent_file_is_not_an_error(self) -> None:
        client = GitHubClient(transport=lambda url: (404, b'{"message":"Not Found"}'))
        self.assertIsNone(client.file_text("owner/repo", "config/sources.yaml", "sha"))
        self.assertEqual(client.errors, [])

    def test_prepare_context_aborts_on_corrupt_history_version(self) -> None:
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        (work / "config").mkdir()
        (work / "output").mkdir()
        (work / "config/sources.yaml").write_text(
            "sources:\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n  name: a-sub\n  kind: url\n",
            encoding="utf-8",
        )
        routes = [
            ("/commits?", [{"sha": "hist1"}, {"sha": "hist2"}]),
            ("/contents/", {"encoding": "base64", "content": "!!!!@@@###"}),
        ]
        client = GitHubClient(transport=_transport(routes))
        cwd = os.getcwd()
        os.chdir(work)
        self.addCleanup(os.chdir, cwd)
        with self.assertRaises(DiscoveryError):
            prepare_context(client, repo="LeilaoMi/x", repo_config_path="config/sources.yaml", history_commits=10)


class A3HistoryPaginationTests(unittest.TestCase):
    """A3：分页上限由 `limit` 推导，提示语与实际拉取行为一致。"""

    @staticmethod
    def _full_pages() -> Any:
        return [{"sha": f"sha{index}"} for index in range(100)]

    def _history(self, limit: int, payload: Any) -> tuple[Any, int]:
        calls: list[str] = []
        client = GitHubClient(transport=_transport([("/commits?", payload)], calls))
        history = client.list_file_commits("owner/repo", "config/sources.yaml", limit=limit)
        return history, len(calls)

    def test_limit_300_pulls_four_pages(self) -> None:
        history, calls = self._history(300, self._full_pages())
        self.assertEqual(len(history.shas), 300)
        self.assertTrue(history.truncated)
        # per_page=100：300 条不足以判定结束，必须再拉一页才确认"超过 300"
        self.assertEqual(calls, 4)

    def test_301_commits_with_short_last_page_is_truncated(self) -> None:
        # 301 条分散在 100/100/100/1 四页：末页短不代表没超限，第 301 条必须算被截断
        pages = [self._full_pages(), self._full_pages(), self._full_pages(), commits(1)]
        calls: list[str] = []
        client = GitHubClient(transport=_paged_transport(pages, calls))
        history = client.list_file_commits("owner/repo", "config/sources.yaml", limit=300)
        self.assertEqual(len(history.shas), 300)
        self.assertTrue(history.truncated)
        self.assertEqual(len(calls), 4)

    def test_300_commits_exactly_is_complete(self) -> None:
        # 恰好 300 条：三页满 + 第四页空 → 不能误报截断
        pages = [self._full_pages(), self._full_pages(), self._full_pages(), []]
        calls: list[str] = []
        client = GitHubClient(transport=_paged_transport(pages, calls))
        history = client.list_file_commits("owner/repo", "config/sources.yaml", limit=300)
        self.assertEqual(len(history.shas), 300)
        self.assertFalse(history.truncated)

    def test_limit_1000_is_not_capped_at_ten_pages(self) -> None:
        history, calls = self._history(1000, self._full_pages())
        self.assertEqual(len(history.shas), 1000)
        self.assertTrue(history.truncated)
        self.assertEqual(calls, 11)

    def test_small_limit_needs_one_page(self) -> None:
        payload = [{"sha": f"sha{index}"} for index in range(51)]
        history, calls = self._history(50, payload)
        self.assertEqual(len(history.shas), 50)
        self.assertTrue(history.truncated)
        self.assertEqual(calls, 1)

    def test_small_limit_complete_history_confirms_with_empty_page(self) -> None:
        # 第一页短页不再直接当作历史结束：必须再翻一页拿到空数组才能确认完整
        payload = [{"sha": f"sha{index}"} for index in range(10)]
        history, calls = self._history(50, payload)
        self.assertEqual(len(history.shas), 10)
        self.assertFalse(history.truncated)
        self.assertEqual(calls, 2)

    def test_truncation_message_reports_the_requested_limit(self) -> None:
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        (work / "config").mkdir()
        (work / "output").mkdir()
        (work / "config/sources.yaml").write_text(
            "sources:\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n  name: a-sub\n  kind: url\n",
            encoding="utf-8",
        )
        commits = [{"sha": f"sha{index}"} for index in range(4)]
        client = GitHubClient(transport=_transport([("/commits?", commits)]))
        cwd = os.getcwd()
        os.chdir(work)
        self.addCleanup(os.chdir, cwd)
        with self.assertRaises(DiscoveryError) as ctx:
            prepare_context(client, repo="LeilaoMi/x", repo_config_path="config/sources.yaml", history_commits=3)
        self.assertIn("3", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
