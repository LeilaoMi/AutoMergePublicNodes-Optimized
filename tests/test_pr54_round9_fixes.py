"""PR #54 第九轮 CodeRabbit 8 条意见的回归测试（先红后绿）。

- R9-1 `append_source_entries`：块标量里的 `#` 行是值，不能当注释——新条目不能插进块标量中间
- R9-2 `append_source_entries`：按 YAML 根映射定位顶层 `sources`，不认嵌套映射里的同名键
- R9-3 `_verify_appended`：原有条目必须逐条不变（只核对新增项发现不了上一类问题）
- R9-4 `write_apply_outputs`：日志替换失败时，只在配置仍是本轮写出版本时才回滚
- R9-5 预期失败也要写本次报告：缺 sing-box 转 DiscoveryError；坏 UTF-8 配置走错误报告
- R9-6 `_url_identity`：userinfo 参与身份，同主机同路径不同凭据不算重复
- R9-7 `_url_identity`：含日期模板的 URL 按原串比较，`%Y` 与 `%y` 不合成一个键
"""
from __future__ import annotations

import asyncio
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import tools.discover_new_sources as dns  # noqa: E402
from core.discovery import DiscoveryError, append_source_entries  # noqa: E402
from tools.discover_new_sources import _verify_appended, make_node_tester, write_apply_outputs  # noqa: E402
from tools.validate_config import _url_identity, validate_sources  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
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


class R9_1BlockScalarCommentTests(unittest.TestCase):
    def test_hash_line_inside_block_scalar_is_not_a_comment(self) -> None:
        original = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: |-\n"
            "    first\n"
            "    # second\n"
        )
        appended = append_source_entries(original, [ENTRY])
        parsed = yaml.safe_load(appended)["sources"]
        self.assertEqual(parsed[0]["name"], "first\n# second")
        self.assertEqual(parsed[1]["url"], ENTRY["url"])
        self.assertEqual(_validate(appended), [])

    def test_trailing_comment_after_last_item_stays_out_of_the_new_entry(self) -> None:
        original = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a-sub\n"
            "  # 尾部注释\n"
        )
        appended = append_source_entries(original, [ENTRY])
        parsed = yaml.safe_load(appended)["sources"]
        self.assertEqual([item["name"] for item in parsed], ["a-sub", "new-one"])
        self.assertEqual(_validate(appended), [])


class R9_2TopLevelSourcesKeyTests(unittest.TestCase):
    def test_nested_sources_key_is_not_targeted(self) -> None:
        original = (
            "metadata:\n"
            "  sources: []\n"
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: a-sub\n"
            "  kind: url\n"
        )
        appended = append_source_entries(original, [ENTRY])
        parsed = yaml.safe_load(appended)
        self.assertEqual([item["name"] for item in parsed["sources"]], ["a-sub", "new-one"])
        self.assertEqual(parsed["metadata"]["sources"], [])
        _verify_appended(appended, [ENTRY], original)
        self.assertEqual(_validate(appended), [])

    def test_missing_sources_key_still_errors(self) -> None:
        with self.assertRaises(DiscoveryError):
            append_source_entries("metadata:\n  sources: []\n", [ENTRY])


class R9_3VerifyOriginalEntriesTests(unittest.TestCase):
    def test_append_that_rewrites_an_old_entry_is_rejected(self) -> None:
        original = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: |-\n"
            "    first\n"
            "    # second\n"
        )
        # 旧实现的产物：新条目插进块标量中间，旧 name 从 `first\n# second` 变成 `first`
        broken = (
            "sources:\n"
            "- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n"
            "  name: |-\n"
            "    first\n"
            "- url: https://raw.githubusercontent.com/new/one/main/sub.txt\n"
            "  name: new-one\n"
            "  kind: url\n"
            "  discovered: 2026-12-21\n"
            "    # second\n"
        )
        with self.assertRaises(DiscoveryError) as ctx:
            _verify_appended(broken, [ENTRY], original)
        self.assertIn("已有条目", str(ctx.exception))

    def test_unchanged_prefix_is_accepted(self) -> None:
        original = "sources:\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n  name: a-sub\n  kind: url\n"
        appended = append_source_entries(original, [ENTRY])
        _verify_appended(appended, [ENTRY], original)


class R9_4RollbackVersionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.work, ignore_errors=True)
        self.config = self.work / "config/sources.yaml"
        self.config.parent.mkdir()
        (self.work / "output").mkdir()
        self.original = (
            "sources:\n- url: https://raw.githubusercontent.com/a/b/main/sub.txt\n  name: a-sub\n  kind: url\n"
        )
        self.config.write_text(self.original, encoding="utf-8")
        self.new_text = append_source_entries(self.original, [ENTRY])
        self.log_path = self.work / "output/source_discovery_log.json"

    def _fail_log_replace(self) -> Any:
        """只让最终 `temp_log.replace(log_path)` 抛 OSError，配置写入与回滚照常走。"""
        real_replace = Path.replace
        log_path = self.log_path

        def replace(source: Path, target: Path) -> Path:
            if Path(target) == log_path:
                raise OSError("disk full")
            return real_replace(source, target)

        return mock.patch.object(Path, "replace", replace)

    def test_rolls_back_when_config_is_still_this_round_output(self) -> None:
        with self._fail_log_replace(), self.assertRaises(DiscoveryError) as ctx:
            write_apply_outputs(self.config, self.original, self.new_text, self.log_path, {"discovered": "2026-12-21"})
        self.assertIn("已回滚", str(ctx.exception))
        self.assertEqual(self.config.read_text(encoding="utf-8"), self.original)

    def test_keeps_newer_edit_instead_of_clobbering_it(self) -> None:
        real_atomic = dns.atomic_write
        edited = self.new_text.replace("  kind: url\n", "  kind: url\n  enabled: false\n", 1)

        def atomic_then_editor_saves(path: Path, text: str) -> None:
            real_atomic(path, text)
            if Path(path) == self.config:
                # 模拟编辑器在配置写完之后保存的开关
                self.config.write_text(edited, encoding="utf-8")

        dns.atomic_write = atomic_then_editor_saves
        try:
            with self._fail_log_replace(), self.assertRaises(DiscoveryError) as ctx:
                write_apply_outputs(
                    self.config, self.original, self.new_text, self.log_path, {"discovered": "2026-12-21"}
                )
        finally:
            dns.atomic_write = real_atomic
        self.assertIn("请人工核对", str(ctx.exception))
        self.assertEqual(self.config.read_text(encoding="utf-8"), edited)

    def test_log_path_that_cannot_be_written_leaves_config_untouched(self) -> None:
        log_path = self.work / "output/log.json"
        with mock.patch.object(dns.tempfile, "mkstemp", side_effect=OSError("disk full")):
            with self.assertRaises(DiscoveryError) as ctx:
                write_apply_outputs(self.config, self.original, self.new_text, log_path, {"x": 1})
        self.assertIn("本次未改动配置", str(ctx.exception))
        self.assertEqual(self.config.read_text(encoding="utf-8"), self.original)
        self.assertFalse(log_path.exists())


class R9_5ExpectedFailureReportsTests(unittest.TestCase):
    def test_missing_singbox_becomes_discovery_error(self) -> None:
        async def go() -> None:
            await make_node_tester("/nonexistent/sing-box", 4, 100, 5)([])

        with self.assertRaises(DiscoveryError) as ctx:
            asyncio.run(go())
        self.assertIn("sing-box", str(ctx.exception))

    def test_invalid_utf8_config_writes_failure_report(self) -> None:
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        (work / "config").mkdir()
        (work / "config/sources.yaml").write_bytes(b"sources:\n- url: https://a/b\xff\n")
        result = subprocess.run(
            [sys.executable, str(ROOT / "tools/discover_new_sources.py")],
            capture_output=True,
            text=True,
            cwd=work,
            timeout=120,
        )
        self.assertEqual(result.returncode, 1)
        self.assertNotIn("Traceback", result.stderr)
        report = work / "output/source_discovery_report.json"
        self.assertTrue(report.exists(), result.stderr[-300:])
        payload = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(payload["status"], "error")
        self.assertIn("UTF-8", payload["error"])


class R9_6UserinfoIdentityTests(unittest.TestCase):
    def test_same_host_and_path_with_different_credentials_is_not_duplicate(self) -> None:
        alice = "https://alice:secret@example.com/sub.txt"
        bob = "https://bob:secret@example.com/sub.txt"
        self.assertNotEqual(_url_identity(alice), _url_identity(bob))
        self.assertEqual(
            _validate(f"sources:\n- url: {alice}\n  name: a\n  kind: url\n- url: {bob}\n  name: b\n  kind: url\n"),
            [],
        )

    def test_same_credentials_written_differently_is_still_duplicate(self) -> None:
        first = "https://alice:secret@Example.com:443/sub.txt"
        second = "https://alice:secret@example.com/sub.txt"
        self.assertEqual(_url_identity(first), _url_identity(second))
        errors = _validate(
            f"sources:\n- url: {first}\n  name: a\n  kind: url\n- url: {second}\n  name: b\n  kind: url\n"
        )
        self.assertEqual(errors, ["源 URL 重复：sources[2]"])
        self.assertNotIn("alice", errors[0])
        self.assertNotIn("secret", errors[0])


class R9_7DateTemplateIdentityTests(unittest.TestCase):
    def test_year_directive_case_is_not_folded(self) -> None:
        long_year = "https://%Y.example.com/sub.txt"
        short_year = "https://%y.example.com/sub.txt"
        self.assertNotEqual(_url_identity(long_year), _url_identity(short_year))
        self.assertEqual(
            _validate(f"sources:\n- url: {long_year}\n  name: y4\n  kind: url\n- url: {short_year}\n  name: y2\n  kind: url\n"),
            [],
        )


if __name__ == "__main__":
    unittest.main()
