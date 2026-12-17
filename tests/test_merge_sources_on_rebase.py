"""`tools/merge_sources_on_rebase.py` 的单元测试（先红后绿）。

合并契约：以条目 URL 身份为键，只把 base→ours 的逐键差异搬到上游版本上；
上游本轮新增的源原样保留。任一侧解析不了就非零退出，不给工作流一份丢掉内容的配置。
工具按 `tools/check_active_sources.py` 的写法读仓库根的固定路径，所以测试 chdir 到临时仓库根。
"""
from __future__ import annotations

import io
import os
import sys
import tempfile
import unittest
from collections.abc import Mapping, Sequence
from contextlib import redirect_stdout
from pathlib import Path
from typing import Any

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.merge_sources_on_rebase import _label, main  # noqa: E402

BASE = """\
sources:
- url: https://example.com/a.txt
  name: a
  kind: url
- url: https://example.com/b.txt
  name: b
  kind: url
  max_nodes: 100
"""

SNAPSHOT_DIR = Path(".git/autonodes-sources")


def _dump(sources: Sequence[Mapping[str, Any]]) -> str:
    return yaml.dump({"sources": sources}, allow_unicode=True, sort_keys=False)


class MergeSourcesOnRebaseTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="merge-sources-")
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        previous = Path.cwd()
        os.chdir(self.root)
        self.addCleanup(os.chdir, previous)
        (self.root / "config").mkdir()
        (self.root / SNAPSHOT_DIR).mkdir(parents=True)

    def write_snapshots(self, base: str, ours: str, theirs: str) -> None:
        (self.root / SNAPSHOT_DIR / "sources.round-start.yaml").write_text(base, encoding="utf-8")
        (self.root / SNAPSHOT_DIR / "sources.round.yaml").write_text(ours, encoding="utf-8")
        (self.root / SNAPSHOT_DIR / "sources.upstream.yaml").write_text(theirs, encoding="utf-8")

    def run_tool(self, mode: str) -> tuple[int, str]:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = main([mode])
        return code, buffer.getvalue()

    def sources_path(self) -> Path:
        return self.root / "config" / "sources.yaml"

    def merged_sources(self) -> dict[str, dict[str, Any]]:
        payload = yaml.safe_load(self.sources_path().read_text(encoding="utf-8"))
        return {entry["url"]: entry for entry in payload["sources"]}

    def test_keeps_upstream_source_and_applies_round_disable(self) -> None:
        """上游追加的新源不能丢，本轮的 enabled: false 要落到上游条目上。"""
        ours = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url", "max_nodes": 100, "enabled": False},
        ])
        theirs = BASE + "- url: https://example.com/new.txt\n  name: new\n  kind: url\n  discovered: 2026-12-21\n"
        self.write_snapshots(BASE, ours, theirs)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        merged = self.merged_sources()
        self.assertEqual(
            sorted(merged), ["https://example.com/a.txt", "https://example.com/b.txt", "https://example.com/new.txt"]
        )
        self.assertIs(merged["https://example.com/b.txt"]["enabled"], False)
        self.assertEqual(merged["https://example.com/new.txt"]["name"], "new")
        self.assertIn("https://example.com/new.txt", stdout)

    def test_field_level_changes_merge_with_upstream_edits(self) -> None:
        """本轮改 max_nodes、上游改名，两边都不能被对方整条覆盖。"""
        ours = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url", "max_nodes": 200},
        ])
        theirs = """\
sources:
- url: https://example.com/a.txt
  name: a
  kind: url
- url: https://example.com/b.txt
  name: b-renamed
  kind: url
  max_nodes: 100
"""
        self.write_snapshots(BASE, ours, theirs)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        entry = self.merged_sources()["https://example.com/b.txt"]
        self.assertEqual(entry["name"], "b-renamed")
        self.assertEqual(entry["max_nodes"], 200)

    def test_round_removal_wins_over_upstream_copy(self) -> None:
        ours = _dump([{"url": "https://example.com/a.txt", "name": "a", "kind": "url"}])
        self.write_snapshots(BASE, ours, BASE)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        self.assertEqual(sorted(self.merged_sources()), ["https://example.com/a.txt"])

    def test_round_addition_is_appended_once(self) -> None:
        added = {"url": "https://example.com/c.txt", "name": "c", "kind": "url"}
        ours = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url", "max_nodes": 100},
            added,
        ])
        theirs = BASE + "- url: https://example.com/c.txt\n  name: c\n  kind: url\n"
        self.write_snapshots(BASE, ours, theirs)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        self.assertEqual(len(self.merged_sources()), 3)

    def test_no_round_change_keeps_upstream_untouched(self) -> None:
        theirs = BASE + "- url: https://example.com/new.txt\n  name: new\n  kind: url\n"
        self.write_snapshots(BASE, BASE, theirs)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        self.assertEqual(
            self.sources_path().read_text(encoding="utf-8").strip(),
            theirs.strip(),
            "本轮没改配置时，合并结果应当就是上游版本",
        )

    def test_unparsable_upstream_exits_without_writing(self) -> None:
        self.write_snapshots(BASE, BASE, 'sources: ["https://example.com/unclosed\n')
        self.sources_path().write_text(BASE, encoding="utf-8")

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 2, stdout)
        self.assertEqual(self.sources_path().read_text(encoding="utf-8"), BASE, "解析失败时不能改写配置")
        self.assertIn("上游配置", stdout)

    def test_check_flags_missing_upstream_source(self) -> None:
        theirs = BASE + "- url: https://example.com/new.txt\n  name: new\n  kind: url\n"
        self.write_snapshots(BASE, BASE, theirs)
        # 旧行为（-Xtheirs）解出来的文件：本轮版本，上游新源不在里面
        self.sources_path().write_text(BASE, encoding="utf-8")

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 1, stdout)
        self.assertIn("https://example.com/new.txt", stdout)

    def test_check_flags_lost_disable_flag(self) -> None:
        ours = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url", "max_nodes": 100, "enabled": False},
        ])
        self.write_snapshots(BASE, ours, BASE)
        self.sources_path().write_text(BASE, encoding="utf-8")

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 1, stdout)
        self.assertIn("https://example.com/b.txt", stdout)
        self.assertIn("enabled", stdout)

    def test_check_flags_unapplied_field_change(self) -> None:
        """本轮把 max_nodes 改成 200、磁盘还是 100：只比 enabled 会漏掉这种不一致。"""
        ours = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url", "max_nodes": 200},
        ])
        self.write_snapshots(BASE, ours, BASE)
        self.sources_path().write_text(BASE, encoding="utf-8")

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 1, stdout)
        self.assertIn("https://example.com/b.txt", stdout)
        self.assertIn("max_nodes", stdout)

    def test_check_flags_dropped_field(self) -> None:
        """本轮删掉 max_nodes、磁盘还留着：字段删除也要能被发现。"""
        ours = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url"},
        ])
        self.write_snapshots(BASE, ours, BASE)
        self.sources_path().write_text(BASE, encoding="utf-8")

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 1, stdout)
        self.assertIn("max_nodes", stdout)

    def test_check_accepts_correctly_merged_file(self) -> None:
        ours = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url", "max_nodes": 100, "enabled": False},
        ])
        theirs = BASE + "- url: https://example.com/new.txt\n  name: new\n  kind: url\n"
        self.write_snapshots(BASE, ours, theirs)
        self.assertEqual(self.run_tool("--write")[0], 0)

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 0, stdout)

    def test_url_identity_ignores_default_port(self) -> None:
        """`:443` 换写法的同一条源不能被当成两条。"""
        base = "sources:\n- url: https://example.com/a.txt\n  name: a\n  kind: url\n"
        ours = "sources:\n- url: https://example.com/a.txt\n  name: a\n  kind: url\n  enabled: false\n"
        theirs = "sources:\n- url: https://example.com:443/a.txt\n  name: a\n  kind: url\n"
        self.write_snapshots(base, ours, theirs)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        payload = yaml.safe_load(self.sources_path().read_text(encoding="utf-8"))
        self.assertEqual(len(payload["sources"]), 1)
        self.assertIs(payload["sources"][0]["enabled"], False)

    def test_check_accepts_equivalent_url_spelling(self) -> None:
        """磁盘与合并结果只差等价写法（`:443`）时不算不一致，不能因此拒绝发布。"""
        base = "sources:\n- url: https://example.com/a.txt\n  name: a\n  kind: url\n"
        theirs = "sources:\n- url: https://example.com:443/a.txt\n  name: a\n  kind: url\n"
        self.write_snapshots(base, base, theirs)
        self.sources_path().write_text(base, encoding="utf-8")

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 0, stdout)

    def test_check_fails_when_actual_has_extra_source(self) -> None:
        """本轮删除的源没被应用（磁盘还留着）时 `--check` 要失败，不能只打一条警告。"""
        ours = _dump([{"url": "https://example.com/a.txt", "name": "a", "kind": "url"}])
        self.write_snapshots(BASE, ours, BASE)
        self.sources_path().write_text(BASE, encoding="utf-8")

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 1, stdout)
        self.assertIn("合并结果之外的源", stdout)
        self.assertIn("https://example.com/b.txt", stdout)

    def test_diagnostics_hide_credentials_of_upstream_added_source(self) -> None:
        """上游新增的带凭据源会进公开的 Actions 日志：摘要只能打脱敏标签。"""
        credential = "https://alice:s3cret@example.com/sub.txt?token=abc123"
        base = _dump([{"url": "https://example.com/a.txt", "name": "a", "kind": "url"}])
        theirs = base + f"- url: {credential}\n  name: cred\n  kind: url\n"
        self.write_snapshots(base, base, theirs)
        self.sources_path().write_text(theirs, encoding="utf-8")

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 0, stdout)
        self.assertIn("***@https://example.com/sub.txt?token=***", stdout)
        self.assertNotIn("alice", stdout)
        self.assertNotIn("s3cret", stdout)
        self.assertNotIn("abc123", stdout)

    def test_diagnostics_hide_credentials_of_mismatched_source(self) -> None:
        """对不上时错误行也要脱敏：拒绝推送之前日志已经打出去了。"""
        credential = "https://alice:s3cret@example.com/sub.txt"
        base = _dump([{"url": "https://example.com/a.txt", "name": "a", "kind": "url"}])
        theirs = base + f"- url: {credential}\n  name: cred\n  kind: url\n"
        self.write_snapshots(base, base, theirs)
        self.sources_path().write_text(base, encoding="utf-8")

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 1, stdout)
        self.assertIn("少了上游的源：***@https://example.com/sub.txt", stdout)
        self.assertNotIn("s3cret", stdout)

    def test_diagnostics_keep_non_secret_query_and_path_at_sign(self) -> None:
        """脱敏只碰凭据与敏感参数：路径里的 `@` 和普通参数照旧打出来。"""
        url = "https://example.com/a@b.txt?page=2"
        base = _dump([{"url": "https://example.com/a.txt", "name": "a", "kind": "url"}])
        theirs = base + f"- url: {url}\n  name: crlf\n  kind: url\n"
        self.write_snapshots(base, base, theirs)
        self.sources_path().write_text(theirs, encoding="utf-8")

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 0, stdout)
        self.assertIn(f"+ {url}", stdout)

    def test_diagnostics_hide_credentials_of_dated_url(self) -> None:
        """含 `%` 的源身份就是原串 URL：凭据在 URL 里，一样不能进日志。"""
        credential = "https://alice:s3cret@example.com/sub%20file?token=abc123"
        base = _dump([{"url": "https://example.com/a.txt", "name": "a", "kind": "url"}])
        theirs = base + f"- url: {credential}\n  name: cred\n  kind: url\n"
        self.write_snapshots(base, base, theirs)
        self.sources_path().write_text(theirs, encoding="utf-8")

        code, stdout = self.run_tool("--check")

        self.assertEqual(code, 0, stdout)
        self.assertIn("https://***@example.com/sub%20file?token=***", stdout)
        self.assertNotIn("alice", stdout)
        self.assertNotIn("s3cret", stdout)
        self.assertNotIn("abc123", stdout)

    def test_yaml_error_does_not_echo_credential_line(self) -> None:
        """YAML 报错只给类型与行列：PyYAML 默认文本会贴出那行源码，那行可能是带凭据的链接。"""
        broken = 'sources:\n- url: "https://alice:s3cret@example.com/sub\n  name: cred\n  kind: url\n'
        self.write_snapshots(BASE, BASE, broken)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 2, stdout)
        self.assertIn("不是合法 YAML", stdout)
        self.assertIn("行", stdout)
        self.assertNotIn("alice", stdout)
        self.assertNotIn("s3cret", stdout)

    def test_withholds_disable_when_upstream_changed_kind(self) -> None:
        """上游把条目改成会展开日期的 `dynamic`：本轮对旧抓取方式的停用不能盖上去。"""
        ours = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url", "max_nodes": 100, "enabled": False},
        ])
        theirs = """\
sources:
- url: https://example.com/a.txt
  name: a
  kind: url
- url: https://example.com/b.txt
  name: b
  kind: dynamic
  max_nodes: 100
"""
        self.write_snapshots(BASE, ours, theirs)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        merged = self.merged_sources()["https://example.com/b.txt"]
        self.assertEqual(merged["kind"], "dynamic")
        self.assertNotIn("enabled", merged)
        self.assertIn("本轮停用未套用", stdout)
        self.assertIn("https://example.com/b.txt", stdout)

    def test_withholds_disable_when_upstream_changed_ignore_protocols(self) -> None:
        """上游改了 ignore_protocols：旧审计的死源结论基于旧过滤规则，不能直接套用。"""
        base = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url",
             "ignore_protocols": ["ssr"]},
        ])
        ours = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url",
             "ignore_protocols": ["ssr"], "enabled": False},
        ])
        theirs = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url",
             "ignore_protocols": ["ssr", "tuic"]},
        ])
        self.write_snapshots(base, ours, theirs)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        merged = self.merged_sources()["https://example.com/b.txt"]
        self.assertEqual(merged["ignore_protocols"], ["ssr", "tuic"])
        self.assertNotIn("enabled", merged)
        self.assertIn("本轮停用未套用", stdout)
        self.assertIn("https://example.com/b.txt", stdout)

    def test_keeps_disable_when_ignore_protocols_only_reordered(self) -> None:
        """ignore_protocols 只是书写顺序不同、集合不变时照旧套用本轮停用。"""
        base = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url",
             "ignore_protocols": ["ssr", "tuic"]},
        ])
        ours = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url",
             "ignore_protocols": ["ssr", "tuic"], "enabled": False},
        ])
        theirs = _dump([
            {"url": "https://example.com/a.txt", "name": "a", "kind": "url"},
            {"url": "https://example.com/b.txt", "name": "b", "kind": "url",
             "ignore_protocols": ["tuic", "ssr"]},
        ])
        self.write_snapshots(base, ours, theirs)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        merged = self.merged_sources()["https://example.com/b.txt"]
        self.assertIs(merged["enabled"], False)
        self.assertNotIn("本轮停用未套用", stdout)

    def test_keeps_date_template_sources_separate(self) -> None:
        """主机模板只有大小写不同的两条源（`%Y` / `%y`）是两条源，停用不能广播给另一条。"""
        upper = {"url": "https://%Y.example.com/a.txt", "name": "upper", "kind": "url"}
        lower = {"url": "https://%y.example.com/a.txt", "name": "lower", "kind": "url"}
        base = _dump([upper, lower])
        ours = _dump([upper, dict(lower, enabled=False)])
        self.write_snapshots(base, ours, base)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        entries = {entry["url"]: entry for entry in yaml.safe_load(self.sources_path().read_text(encoding="utf-8"))["sources"]}
        self.assertIs(entries["https://%y.example.com/a.txt"]["enabled"], False)
        self.assertNotIn("enabled", entries["https://%Y.example.com/a.txt"], stdout)

    def test_keeps_sources_with_different_credentials_separate(self) -> None:
        """同主机同路径、但凭据不同的两条源也不能合成一条，停用只落到本轮的条目上。"""
        first = {"url": "https://u1:p1@example.com/a.txt", "name": "first", "kind": "url"}
        second = {"url": "https://u2:p2@example.com/a.txt", "name": "second", "kind": "url"}
        base = _dump([first, second])
        ours = _dump([dict(first, enabled=False), second])
        self.write_snapshots(base, ours, base)

        code, stdout = self.run_tool("--write")

        self.assertEqual(code, 0, stdout)
        entries = {entry["url"]: entry for entry in yaml.safe_load(self.sources_path().read_text(encoding="utf-8"))["sources"]}
        self.assertIs(entries["https://u1:p1@example.com/a.txt"]["enabled"], False)
        self.assertNotIn("enabled", entries["https://u2:p2@example.com/a.txt"], stdout)


class SourceLabelTests(unittest.TestCase):
    """诊断标签的约定：两种身份形态都遮凭据，路径里的 `@` 与普通参数照旧。"""

    def test_masks_both_identity_shapes(self) -> None:
        self.assertEqual(
            _label("alice:s3cret@https://example.com/a.txt?token=abc"),
            "***@https://example.com/a.txt?token=***",
        )
        self.assertEqual(
            _label("https://alice:s3cret@example.com/sub%20file"),
            "https://***@example.com/sub%20file",
        )
        self.assertEqual(_label("alice:s3cret@example.com/sub%20file"), "***@example.com/sub%20file")
        self.assertEqual(_label("https://example.com/a@b.txt?page=2"), "https://example.com/a@b.txt?page=2")
        self.assertEqual(_label("https://example.com/%Y/a.txt"), "https://example.com/%Y/a.txt")
        # 查询参数名先百分号解码再匹配敏感词：`?to%6Ben=` / `?%74oken=` 同样遮值
        self.assertEqual(_label("https://example.com/a.txt?to%6Ben=abc"), "https://example.com/a.txt?to%6Ben=***")
        self.assertEqual(_label("https://example.com/a.txt?%74oken=abc&page=2"), "https://example.com/a.txt?%74oken=***&page=2")


if __name__ == "__main__":
    unittest.main()
