"""PR #54 第十轮留档 8 项的回归测试（先红后绿）。

- A1 `load_discovery_log`：只有文件不存在才算空历史；损坏/结构不合格必须抛 DiscoveryError，
  `--apply` 不能拿空历史覆盖旧日志
- A2 `write_apply_outputs`：日志临时文件用独占随机名，不再共用固定 `<log>.tmp`
- #1 `normalize_source_url`：raw.githubusercontent.com 的 `/refs/heads/<branch>/` 归一到 `/<branch>/`
- #2 `_sources_last_item_end_line`：自引用 YAML 别名不能死循环
- #3 `_sources_last_item_end_line`：跨行流式条目的插入点在闭合 `}` 之后
- #4 `list_file_commits`：非空短页继续翻，只有空数组才认历史结束
- #6 `_resolve_host_ips`：非法主机名抛的 UnicodeError 按解析失败处理，不中止整轮
- #7 `validate_sources`：重复源报错只给 `sources[n]` 位置，不把带凭据的 URL 写进日志
"""
from __future__ import annotations

import asyncio
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import yaml  # noqa: E402

import tools.discover_new_sources as dns  # noqa: E402
from core.discovery import (  # noqa: E402
    DiscoveryError,
    GitHubClient,
    append_source_entries,
    load_discovery_log,
    normalize_source_url,
)
from tools.discover_new_sources import _resolve_host_ips, _verify_appended, write_apply_outputs  # noqa: E402
from tools.validate_config import validate_sources  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
ENTRY = {
    "url": "https://raw.githubusercontent.com/new/one/main/sub.txt",
    "name": "new-one",
    "kind": "url",
    "discovered": "2026-12-21",
}
ORIGINAL = (
    "sources:\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
    "  name: a-sub\n  kind: url\n"
)


def _validate(text: str) -> list[str]:
    tmp = Path(tempfile.mkdtemp())
    try:
        (tmp / "sources.yaml").write_text(text, encoding="utf-8")
        return validate_sources(str(tmp / "sources.yaml"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


class A1DiscoveryLogFailClosedTests(unittest.TestCase):
    def test_corrupt_json_raises(self) -> None:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        broken = tmp / "log.json"
        broken.write_text("{not json", encoding="utf-8")
        with self.assertRaises(DiscoveryError):
            load_discovery_log(broken)

    def test_invalid_structure_raises(self) -> None:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        for name, content in (
            ("missing-runs.json", json.dumps({"foo": 1})),
            ("bad-runs.json", json.dumps({"runs": {"not": "a list"}})),
            ("scalar.json", json.dumps("just-a-string")),
        ):
            path = tmp / name
            path.write_text(content, encoding="utf-8")
            with self.assertRaises(DiscoveryError, msg=name):
                load_discovery_log(path)

    def test_non_utf8_raises(self) -> None:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        bad = tmp / "log.json"
        bad.write_bytes(b"\xff\xfe")
        with self.assertRaises(DiscoveryError):
            load_discovery_log(bad)

    def test_missing_file_still_empty_history(self) -> None:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        self.assertEqual(load_discovery_log(tmp / "missing.json"), [])

    def test_apply_with_corrupt_log_leaves_config_and_log_untouched(self) -> None:
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        config = work / "config/sources.yaml"
        config.parent.mkdir()
        config.write_text(ORIGINAL, encoding="utf-8")
        log_path = work / "output/source_discovery_log.json"
        log_path.parent.mkdir()
        log_path.write_text("{broken", encoding="utf-8")
        new_text = append_source_entries(ORIGINAL, [ENTRY])
        with self.assertRaises(DiscoveryError):
            write_apply_outputs(config, ORIGINAL, new_text, log_path, {"discovered": "2026-12-21"})
        self.assertEqual(config.read_text(encoding="utf-8"), ORIGINAL)
        self.assertEqual(log_path.read_text(encoding="utf-8"), "{broken")


class A2UniqueLogTempTests(unittest.TestCase):
    def test_legacy_shared_tmp_name_is_not_used_for_log_replace(self) -> None:
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        config = work / "config/sources.yaml"
        config.parent.mkdir()
        config.write_text(ORIGINAL, encoding="utf-8")
        log_path = work / "output/source_discovery_log.json"
        legacy_tmp = log_path.with_name(f"{log_path.name}.tmp")
        new_text = append_source_entries(ORIGINAL, [ENTRY])
        real_atomic = dns.atomic_write

        def atomic_then_other_process_writes_legacy_tmp(path: Path, text: str) -> None:
            real_atomic(path, text)
            if Path(path) == config:
                # 模拟另一个仍用固定 `<log>.tmp` 的进程在本进程配置写完后写入同名文件
                log_path.parent.mkdir(parents=True, exist_ok=True)
                legacy_tmp.write_text("from another process", encoding="utf-8")

        dns.atomic_write = atomic_then_other_process_writes_legacy_tmp
        try:
            write_apply_outputs(config, ORIGINAL, new_text, log_path, {"discovered": "2026-12-21"})
        finally:
            dns.atomic_write = real_atomic
        payload = json.loads(log_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["runs"][-1]["discovered"], "2026-12-21")
        self.assertEqual(legacy_tmp.read_text(encoding="utf-8"), "from another process")

    def test_no_temp_files_left_after_success(self) -> None:
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        config = work / "config/sources.yaml"
        config.parent.mkdir()
        config.write_text(ORIGINAL, encoding="utf-8")
        log_path = work / "output/source_discovery_log.json"
        new_text = append_source_entries(ORIGINAL, [ENTRY])
        write_apply_outputs(config, ORIGINAL, new_text, log_path, {"discovered": "2026-12-21"})
        self.assertEqual(sorted(p.name for p in log_path.parent.iterdir()), ["source_discovery_log.json"])


class RefHeadsNormalizationTests(unittest.TestCase):
    def test_refs_heads_and_short_branch_normalize_to_same_key(self) -> None:
        long_form = "https://raw.githubusercontent.com/o/r/refs/heads/main/sub.txt"
        short_form = "https://raw.githubusercontent.com/o/r/main/sub.txt"
        self.assertEqual(normalize_source_url(long_form), normalize_source_url(short_form))
        self.assertEqual(normalize_source_url(short_form), short_form)

    def test_validate_config_flags_mixed_branch_forms_as_duplicate(self) -> None:
        text = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/o/r/refs/heads/main/sub.txt\n"
            "  name: a\n  kind: url\n"
            "- url: https://raw.githubusercontent.com/o/r/main/sub.txt\n"
            "  name: b\n  kind: url\n"
        )
        self.assertEqual(_validate(text), ["源 URL 重复：sources[2]"])

    def test_non_raw_host_is_not_rewritten(self) -> None:
        url = "https://example.com/o/r/refs/heads/main/sub.txt"
        self.assertEqual(normalize_source_url(url), url)


class LastItemEndLineTests(unittest.TestCase):
    def test_self_referential_alias_terminates_and_appends(self) -> None:
        script = (
            "import sys, yaml\n"
            f"sys.path.insert(0, {str(ROOT)!r})\n"
            "from core.discovery import append_source_entries\n"
            "cfg = 'sources:\\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\\n"
            "  name: a\\n  kind: url\\n  meta: &self [*self]\\n'\n"
            "entry = {'url': 'https://raw.githubusercontent.com/new/one/main/sub.txt', "
            "'name': 'new-one', 'kind': 'url', 'discovered': '2026-12-21'}\n"
            "out = append_source_entries(cfg, [entry])\n"
            "data = yaml.safe_load(out)\n"
            "print(data['sources'][-1]['name'])\n"
        )
        result = subprocess.run(
            [sys.executable, "-c", script], capture_output=True, text=True, timeout=20
        )
        self.assertEqual(result.returncode, 0, result.stderr[-500:])
        self.assertEqual(result.stdout.strip(), "new-one")

    def test_multiline_flow_mapping_inserts_after_closing_brace(self) -> None:
        original = (
            "sources:\n"
            "- {\n"
            "    url: https://raw.githubusercontent.com/a/b/main/sub.txt,\n"
            "    name: a-sub,\n"
            "    kind: url\n"
            "  }\n"
        )
        appended = append_source_entries(original, [ENTRY])
        parsed = yaml.safe_load(appended)["sources"]
        self.assertEqual([item["name"] for item in parsed], ["a-sub", "new-one"])
        _verify_appended(appended, [ENTRY], original)
        self.assertEqual(_validate(appended), [])


def _paged(pages: list[Any], calls: list[str] | None = None) -> Any:
    def handler(url: str) -> tuple[int, bytes]:
        if calls is not None:
            calls.append(url)
        match = re.search(r"[?&]page=(\d+)", url)
        index = int(match.group(1)) if match else 1
        body = pages[index - 1] if 1 <= index <= len(pages) else []
        if body is None:
            return 500, b"boom"
        return 200, json.dumps(body).encode("utf-8")

    return handler


class ShortPagePaginationTests(unittest.TestCase):
    def test_short_non_empty_page_continues_to_next_page(self) -> None:
        calls: list[str] = []
        client = GitHubClient(transport=_paged([[{"sha": "a"}], [{"sha": "b"}], []], calls))
        history = client.list_file_commits("o/r", "config/sources.yaml", limit=300)
        self.assertEqual(history.shas, ["a", "b"])
        self.assertFalse(history.truncated)
        self.assertEqual(len(calls), 3)
        self.assertIn("page=2", calls[1])

    def test_short_pages_past_limit_are_truncated(self) -> None:
        calls: list[str] = []
        client = GitHubClient(transport=_paged([[{"sha": "a"}], [{"sha": "b"}], []], calls))
        history = client.list_file_commits("o/r", "config/sources.yaml", limit=1)
        self.assertEqual(history.shas, ["a"])
        self.assertTrue(history.truncated)
        self.assertEqual(len(calls), 2)

    def test_short_page_then_http_error_is_truncated(self) -> None:
        client = GitHubClient(transport=_paged([[{"sha": "a"}], None]))
        history = client.list_file_commits("o/r", "config/sources.yaml", limit=300)
        self.assertEqual(history.shas, ["a"])
        self.assertTrue(history.truncated)
        self.assertTrue(client.errors)


class ResolveHostUnicodeErrorTests(unittest.TestCase):
    def test_overlong_host_label_is_dropped_not_raised(self) -> None:
        async def go() -> list[str]:
            return await _resolve_host_ips("a" * 64 + ".example.com", 443, 1.0)

        self.assertEqual(asyncio.run(go()), [])


class DuplicateUrlRedactionTests(unittest.TestCase):
    def test_duplicate_error_reports_position_without_credentials(self) -> None:
        text = (
            "sources:\n"
            "- url: https://alice:secret@example.com:443/sub.txt\n"
            "  name: a\n  kind: url\n"
            "- url: https://alice:secret@example.com/sub.txt\n"
            "  name: b\n  kind: url\n"
        )
        errors = _validate(text)
        self.assertEqual(errors, ["源 URL 重复：sources[2]"])
        self.assertNotIn("alice", errors[0])
        self.assertNotIn("secret", errors[0])


if __name__ == "__main__":
    unittest.main()
