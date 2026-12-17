"""PR #54 第七轮 CodeRabbit 意见（#3/#4/#5/#8/#9/#10）回归测试（先红后绿）。

- #3：`- ignore_protocols:` 这类打头的条目，续行缩进不能取 4 空格嵌套列表的缩进
- #4：历史版本 YAML 坏掉时必须 fail-closed 并带上 commit SHA，不能静默漏 URL
- #5：README 的 fork 说明必须点明 `--repo owner/repo`
- #8：先按白名单/黑名单/已配置过滤候选文件，再按 `max_files_per_repo` 取名额
- #9：日志写不进去时回滚配置，不在本地 `--apply` 留下无日志的新增源
- #10：`validate_config` 按归一化口径查重（`:443` 与省略端口是同一个源）
"""
from __future__ import annotations

import asyncio
import base64
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from collections import Counter
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.discovery import (
    DiscoveryError,
    DiscoveryPolicy,
    GitHubClient,
    RepoInfo,
    TreeFile,
    append_source_entries,
    build_raw_url,
    extract_source_urls,
    historical_removed_urls,
    normalize_source_url,
    parse_sources_config,
    url_rejection_reason,
)
from tools import discover_new_sources as dns
from tools.discover_new_sources import (
    DiscoveryDeps,
    _repo_candidates,
    build_parser,
    prepare_context,
    run_discovery,
    write_apply_outputs,
)
from tools.validate_config import validate_sources

ROOT = Path(__file__).resolve().parents[1]
NOW = datetime(2026, 12, 17, tzinfo=UTC)

ENTRY = {
    "url": "https://raw.githubusercontent.com/new/one/main/sub.txt",
    "name": "new-one",
    "kind": "url",
    "discovered": "2026-12-21",
}


def _append_and_validate(config_text: str) -> tuple[str, list[str]]:
    appended = append_source_entries(config_text, [ENTRY])
    tmp_dir = Path(tempfile.mkdtemp())
    try:
        target = tmp_dir / "sources.yaml"
        target.write_text(appended, encoding="utf-8")
        return appended, validate_sources(str(target))
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def _base64_file(text: str) -> dict[str, Any]:
    return {"encoding": "base64", "content": base64.b64encode(text.encode("utf-8")).decode("ascii")}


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


def _transport(routes: list[tuple[str, Any]]) -> Any:
    def _handler(url: str) -> tuple[int, bytes]:
        for prefix, payload in routes:
            if prefix in url:
                body = payload(url) if callable(payload) else payload
                if body is None:
                    return 404, b'{"message":"Not Found"}'
                return 200, json.dumps(_page_commits(url, body)).encode("utf-8")
        return 404, b'{"message":"Not Found"}'

    return _handler


CURRENT_CONFIG = (
    "sources:\n"
    "- url: https://raw.githubusercontent.com/existing/one/main/sub.txt\n"
    "  name: existing-one\n"
    "  kind: url\n"
)


class Round7ContinuationIndentTests(unittest.TestCase):
    """#3：续行缩进只认映射键行，不能被嵌套列表的 4 空格骗到。"""

    def test_nested_ignore_protocols_first_key_keeps_two_space_items(self) -> None:
        original = (
            "sources:\n"
            "- ignore_protocols:\n"
            "    - ssr\n"
            "  url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a-sub\n"
            "  kind: url\n"
        )
        appended, errors = _append_and_validate(original)
        self.assertEqual(errors, [])
        self.assertIn(
            "- url: https://raw.githubusercontent.com/new/one/main/sub.txt\n  name: new-one\n",
            appended,
        )

    def test_nested_list_only_entry_falls_back_to_two_spaces(self) -> None:
        # 两空格缩进的块：嵌套列表在 6 空格，新条目续行必须是 4 空格
        original = (
            "sources:\n"
            "  - ignore_protocols:\n"
            "      - ssr\n"
            "    url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "    name: a-sub\n"
        )
        appended, errors = _append_and_validate(original)
        self.assertEqual(errors, [])
        self.assertIn(
            "  - url: https://raw.githubusercontent.com/new/one/main/sub.txt\n    name: new-one\n",
            appended,
        )

    def test_nested_list_after_url_key_keeps_existing_indent(self) -> None:
        original = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a-sub\n"
            "  ignore_protocols:\n"
            "    - ssr\n"
            "  kind: url\n"
        )
        appended, errors = _append_and_validate(original)
        self.assertEqual(errors, [])
        self.assertIn(
            "- url: https://raw.githubusercontent.com/new/one/main/sub.txt\n  name: new-one\n",
            appended,
        )

    def test_deeply_nested_mapping_still_uses_first_mapping_indent(self) -> None:
        # 嵌套映射本身是合法的续行：取它的一级缩进（2 空格），不能取内部的 4 空格
        original = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  meta:\n"
            "    owner: a\n"
            "  name: a-sub\n"
        )
        appended, errors = _append_and_validate(original)
        self.assertEqual(errors, [])
        self.assertIn(
            "- url: https://raw.githubusercontent.com/new/one/main/sub.txt\n  name: new-one\n",
            appended,
        )


class Round7HistoryParseFailClosedTests(unittest.TestCase):
    """#4：合法空列表与解析失败要分开；历史版本坏掉时带 SHA 中止。"""

    def test_parse_sources_config_separates_empty_list_from_broken_yaml(self) -> None:
        ok, entries = parse_sources_config("sources: []\n")
        self.assertTrue(ok)
        self.assertEqual(entries, [])

        broken_ok, broken_entries = parse_sources_config(
            "sources: [\n- https://raw.githubusercontent.com/a/b/main/sub.txt\n"
        )
        self.assertFalse(broken_ok)
        self.assertEqual(broken_entries, [])

    def test_broken_history_version_raises_with_commit_sha(self) -> None:
        broken = "sources: [\n- https://raw.githubusercontent.com/old/one/main/sub.txt\n"
        with self.assertRaises(DiscoveryError) as ctx:
            historical_removed_urls([("abc1234", broken)], CURRENT_CONFIG)
        self.assertIn("abc1234", str(ctx.exception))

    def test_valid_history_string_entries_still_count_as_removed(self) -> None:
        old = "sources:\n- https://raw.githubusercontent.com/old/one/main/sub.txt\n"
        self.assertEqual(
            historical_removed_urls([("sha1", old)], CURRENT_CONFIG),
            {"https://raw.githubusercontent.com/old/one/main/sub.txt"},
        )

    def test_prepare_context_aborts_on_unparsable_history_version(self) -> None:
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        (work / "config").mkdir()
        (work / "output").mkdir()
        (work / "config/sources.yaml").write_text(CURRENT_CONFIG, encoding="utf-8")
        routes = [
            ("/commits?", [{"sha": "deadbeef"}]),
            ("/contents/", _base64_file("sources: [\n- https://raw.githubusercontent.com/x/y/main/z.txt\n")),
        ]
        client = GitHubClient(transport=_transport(routes))
        cwd = os.getcwd()
        os.chdir(work)
        self.addCleanup(os.chdir, cwd)
        with self.assertRaises(DiscoveryError) as ctx:
            prepare_context(client, repo="LeilaoMi/x", repo_config_path="config/sources.yaml", history_commits=10)
        self.assertIn("deadbeef", str(ctx.exception))

    def test_extract_source_urls_still_tolerant_for_current_config(self) -> None:
        # 当前配置在 prepare_context 里已经先过了 sources_list_is_valid，这里保持兜底行为不变
        text = "sources:\n- url: https://a/1\n- url: https://a/2\nbroken: [\n"
        self.assertEqual(extract_source_urls(text), {"https://a/1", "https://a/2"})


def _repo(full_name: str = "owner1/repo1") -> RepoInfo:
    return RepoInfo(full_name, 10, False, False, NOW - timedelta(days=300), NOW, "main")


class _TreeOnlyClient:
    """只实现 `_repo_candidates` 用得到的两个方法。"""

    def __init__(self, tree: list[TreeFile], readme: str | None = None) -> None:
        self.tree = tree
        self.readme = readme
        self.tree_calls = 0
        self.readme_calls = 0

    def list_tree(self, full_name: str, ref: str) -> list[TreeFile]:
        self.tree_calls += 1
        return self.tree

    def file_text(self, full_name: str, path: str, ref: str) -> str | None:
        self.readme_calls += 1
        return self.readme


class Round7CandidateFilterOrderTests(unittest.TestCase):
    """#8：先过滤再占名额，不合格/已配置文件不能挤掉合格文件或 README 兜底。"""

    def test_encoded_and_known_files_do_not_consume_quota(self) -> None:
        repo = _repo()
        tree = [
            TreeFile("sub extra.yaml", 9000),  # 路径带空格 → 拼出的 URL 含 %20，必被白名单拒
            TreeFile("sub.txt", 9000),  # 已配置
            TreeFile("nodes.txt", 9000),  # 唯一合格候选
        ]
        client = _TreeOnlyClient(tree)
        seen = {normalize_source_url(build_raw_url(repo.full_name, "main", "sub.txt"))}
        stats: Counter[str] = Counter()
        out = _repo_candidates(
            client, repo, DiscoveryPolicy(), seen, stats, NOW, {repo.full_name: repo}  # type: ignore[arg-type]
        )
        self.assertEqual([candidate.path for candidate in out], ["nodes.txt"])
        self.assertEqual(stats["known-url"], 1)

    def test_all_files_filtered_falls_back_to_readme(self) -> None:
        repo = _repo()
        tree = [TreeFile("sub extra.yaml", 9000), TreeFile("nodes extra.txt", 9000)]
        readme = "subscription: https://raw.githubusercontent.com/owner1/repo1/main/all.txt\n"
        client = _TreeOnlyClient(tree, readme)
        stats: Counter[str] = Counter()
        out = _repo_candidates(
            client, repo, DiscoveryPolicy(), set(), stats, NOW, {repo.full_name: repo}  # type: ignore[arg-type]
        )
        self.assertEqual([candidate.url for candidate in out], [
            "https://raw.githubusercontent.com/owner1/repo1/main/all.txt"
        ])
        self.assertEqual(out[0].origin, "readme")

    def test_quota_still_caps_accepted_files(self) -> None:
        repo = _repo()
        tree = [TreeFile("nodes-1.txt", 9000), TreeFile("nodes-2.txt", 9000), TreeFile("nodes-3.txt", 9000)]
        client = _TreeOnlyClient(tree)
        stats: Counter[str] = Counter()
        out = _repo_candidates(
            client, repo, DiscoveryPolicy(max_files_per_repo=2), seen=set(), stats=stats,  # type: ignore[arg-type]
            now=NOW, repo_cache={repo.full_name: repo},
        )
        self.assertEqual(len(out), 2)

    def test_rejected_url_reason_matches_whitelist(self) -> None:
        # 前提校验：这两类文件确实过不了白名单，测试的前提不是假设
        repo = _repo()
        self.assertEqual(
            url_rejection_reason(build_raw_url(repo.full_name, "main", "sub extra.yaml")),
            "url-encoded-url",
        )


class Round7ApplyAtomicityTests(unittest.TestCase):
    """#9：日志写失败必须回滚配置。"""

    def setUp(self) -> None:
        self.work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.work, ignore_errors=True)
        (self.work / "config").mkdir()
        (self.work / "output").mkdir()
        self.config = self.work / "config/sources.yaml"
        self.config.write_text(CURRENT_CONFIG, encoding="utf-8")
        self.record = {"discovered": "2026-12-21", "accepted": []}

    def test_write_apply_outputs_rolls_back_config_when_log_fails(self) -> None:
        blocker = self.work / "output/blocked"
        blocker.write_text("not a directory\n", encoding="utf-8")
        broken_log = blocker / "log.json"
        new_text = append_source_entries(CURRENT_CONFIG, [ENTRY])
        with self.assertRaises(DiscoveryError):
            write_apply_outputs(self.config, CURRENT_CONFIG, new_text, broken_log, self.record)
        self.assertEqual(self.config.read_text(encoding="utf-8"), CURRENT_CONFIG)
        self.assertFalse(broken_log.exists())

    def test_write_apply_outputs_writes_both_when_log_is_writable(self) -> None:
        new_text = append_source_entries(CURRENT_CONFIG, [ENTRY])
        log_path = self.work / "output/source_discovery_log.json"
        write_apply_outputs(self.config, CURRENT_CONFIG, new_text, log_path, self.record)
        self.assertEqual(self.config.read_text(encoding="utf-8"), new_text)
        payload = json.loads(log_path.read_text(encoding="utf-8"))
        self.assertEqual(len(payload["runs"]), 1)

    def test_run_discovery_rolls_back_when_log_unwritable(self) -> None:
        pool = self.work / "output/all.urls"
        pool.write_text(_node_text(8, offset=500), encoding="utf-8")
        blocker = self.work / "output/blocked"
        blocker.write_text("not a directory\n", encoding="utf-8")
        cwd = os.getcwd()
        os.chdir(self.work)
        self.addCleanup(os.chdir, cwd)
        deps = _deps()
        with mock.patch.object(dns, "LOG_PATH", blocker / "log.json"):
            with self.assertRaises(DiscoveryError):
                with contextlib.redirect_stdout(io.StringIO()):
                    asyncio.run(
                        run_discovery(
                            build_parser().parse_args(
                                ["--apply", "--today", "2026-12-21", "--repo", "LeilaoMi/x"]
                            ),
                            deps,
                            now=NOW,
                        )
                    )
        self.assertEqual(self.config.read_text(encoding="utf-8"), CURRENT_CONFIG)


def _node_text(count: int, offset: int = 0) -> str:
    return "\n".join(
        f"vless://00000000-0000-0000-0000-{index:012d}@1.2.3.{(index % 250) + 1}:443"
        f"?encryption=none&security=tls&sni=example.com#node-{index}"
        for index in range(offset, offset + count)
    )


def _repo_payload(full_name: str) -> dict[str, Any]:
    return {
        "full_name": full_name,
        "stargazers_count": 10,
        "fork": False,
        "archived": False,
        "created_at": (NOW - timedelta(days=300)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pushed_at": (NOW - timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "default_branch": "main",
    }


ACCEPT_CANDIDATE = "https://raw.githubusercontent.com/owner1/repo1/main/sub.txt"


def _deps() -> DiscoveryDeps:
    routes: list[tuple[str, Any]] = [
        ("/repos/LeilaoMi/x/commits?", [{"sha": "hist1"}]),
        ("/repos/LeilaoMi/x/contents/config/sources.yaml", _base64_file(CURRENT_CONFIG)),
        ("/search/repositories", lambda url: {"items": [_repo_payload("owner1/repo1")]} if "v2ray" in url else {"items": []}),
        ("/repos/owner1/repo1/git/trees/main", {"tree": [{"path": "sub.txt", "type": "blob", "size": 9000}]}),
    ]
    contents = {ACCEPT_CANDIDATE: _node_text(20, offset=1000)}

    async def _fetch(url: str, timeout: int) -> tuple[bool, str, int]:
        text = contents.get(url)
        if text is None:
            return False, "HTTP 404", 0
        return True, text, len(text)

    async def _test(nodes: Any) -> list[bool]:
        return [True] * len(nodes)

    return DiscoveryDeps(client=GitHubClient(transport=_transport(routes)), fetch_text=_fetch, test_nodes=_test)


class Round7NormalizedDuplicateTests(unittest.TestCase):
    """#10：`validate_config` 必须按发现侧的归一化口径查重。"""

    def _errors(self, text: str) -> list[str]:
        tmp_dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp_dir, ignore_errors=True)
        target = tmp_dir / "sources.yaml"
        target.write_text(text, encoding="utf-8")
        return validate_sources(str(target))

    def test_default_port_variant_is_rejected(self) -> None:
        text = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com:443/a/b/main/sub.txt\n"
            "  name: a\n"
            "  kind: url\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: b\n"
            "  kind: url\n"
        )
        errors = self._errors(text)
        self.assertTrue(any("重复" in error for error in errors), errors)

    def test_host_case_variant_is_rejected(self) -> None:
        text = (
            "sources:\n"
            "- url: https://RAW.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a\n"
            "  kind: url\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: b\n"
            "  kind: url\n"
        )
        errors = self._errors(text)
        self.assertTrue(any("重复" in error for error in errors), errors)

    def test_distinct_urls_are_not_flagged(self) -> None:
        text = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a\n"
            "  kind: url\n"
            "- url: https://raw.githubusercontent.com/a/b/main/clash.yaml\n"
            "  name: b\n"
            "  kind: url\n"
        )
        self.assertEqual(self._errors(text), [])

    def test_non_default_port_is_a_different_source(self) -> None:
        text = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a\n"
            "  kind: url\n"
            "- url: https://raw.githubusercontent.com:8443/a/b/main/sub.txt\n"
            "  name: b\n"
            "  kind: url\n"
        )
        self.assertEqual(self._errors(text), [])


class Round7ForkDocTests(unittest.TestCase):
    """#5：README 必须说明 fork 仓库要传 `--repo`。"""

    def test_readme_documents_repo_flag_for_forks(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        section = readme[readme.index("### 每周自动发现"):]
        section = section[: section.index("---")]
        self.assertIn("--repo", section)
        self.assertIn("fork", section.lower())


if __name__ == "__main__":
    unittest.main()
