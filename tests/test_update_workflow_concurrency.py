"""update.yml 与 discover-sources.yml 并发写 `config/sources.yaml` 的回归测试（先红后绿）。

真实顺序：`discover-sources.yml` 先把新源追加到 `config/sources.yaml` 并推送；`update.yml`
在更早的 commit 上跑完，本轮 `audit_sources.py` 的自动禁用写回把末尾的源标成
`enabled: false`，两处改动都在文件尾部，rebase 必然撞车。旧的
`git pull --rebase --strategy-option=theirs` 用本轮基于旧 commit 的整份配置解掉冲突，
上游刚追加的新源被静默丢弃，退出码还是 0。

测试直接跑 `update.yml` 里 `Commit & push` 步骤的 shell（从 workflow YAML 原样取出），
在临时 git 仓库里用真实 `tools/audit_sources.py`、`core/discovery.append_source_entries`
造出两侧改动，所以 workflow 脚本本身被回归覆盖，不是另写一份等价逻辑。
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]

ALIVE_URL = "https://example.com/alive.txt"
DEAD_URL = "https://example.com/dead.txt"
TAIL_URL = "https://example.com/tail.txt"
NEW_URL = "https://example.com/discovered.txt"
LATE_URL = "https://example.com/late.txt"

SEED_CONFIG = """\
sources:
- url: https://example.com/alive.txt
  name: alive
  kind: url
- url: https://example.com/dead.txt
  name: dead
  kind: url
- url: https://example.com/tail.txt
  name: tail
  kind: url
"""


def commit_push_block() -> str:
    """取 update.yml 里 `Commit & push` 步骤的 run 脚本。"""
    workflow = yaml.safe_load((ROOT / ".github" / "workflows" / "update.yml").read_text(encoding="utf-8"))
    for step in workflow["jobs"]["update"]["steps"]:
        if step.get("name") == "Commit & push":
            return step["run"]
    raise AssertionError("update.yml 里找不到 Commit & push 步骤")


class WorkflowSandbox:
    """一个临时 origin + 两份工作副本：upd 模拟 update.yml，disc 模拟 discover-sources.yml。"""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.origin = root / "origin.git"
        self.env = dict(os.environ)
        # 字节码文件会变成无人跟踪的漂移物，rebase 撞上就会换掉失败原因
        self.env["PYTHONDONTWRITEBYTECODE"] = "1"
        self.env["RUNNER_TEMP"] = str(root / "runner-temp")
        self.env["DEFAULT_BRANCH"] = "main"
        (root / "runner-temp").mkdir(parents=True, exist_ok=True)
        self.git("init", "-q", "--bare", "-b", "main", str(self.origin), cwd=root)
        self._seed()
        self.upd = self._clone("upd")
        self.disc = self._clone("disc")

    def git(self, *args: str, cwd: Path) -> subprocess.CompletedProcess[str]:
        return self._run(["git", *args], cwd)

    def _run(self, cmd: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
        result = subprocess.run(cmd, cwd=cwd, env=self.env, capture_output=True, text=True)
        if result.returncode != 0:
            raise AssertionError(f"{cmd} 失败（{cwd}）：\n{result.stdout}\n{result.stderr}")
        return result

    def python(self, code: str, cwd: Path) -> subprocess.CompletedProcess[str]:
        return self._run([sys.executable, "-B", "-c", code], cwd)

    def _seed(self) -> None:
        seed = self.root / "seed"
        seed.mkdir()
        for name in ("tools", "core"):
            shutil.copytree(ROOT / name, seed / name, ignore=shutil.ignore_patterns("__pycache__"))
        (seed / "config").mkdir()
        for extra in sorted((ROOT / "config").glob("*.yaml")):
            if extra.name != "sources.yaml":
                shutil.copy(extra, seed / "config" / extra.name)
        (seed / "config" / "sources.yaml").write_text(SEED_CONFIG, encoding="utf-8")
        (seed / ".gitignore").write_text((ROOT / ".gitignore").read_text(encoding="utf-8"), encoding="utf-8")
        (seed / "README.md").write_text("# nodes\n\nold readme\n", encoding="utf-8")
        (seed / "output").mkdir()
        (seed / "output" / "stats.json").write_text('{"round": "old"}\n', encoding="utf-8")
        (seed / "output" / "verified.txt").write_text("old-nodes\n", encoding="utf-8")
        self.git("init", "-q", "-b", "main", cwd=seed)
        self.git("config", "user.email", "seed@example.com", cwd=seed)
        self.git("config", "user.name", "seed", cwd=seed)
        self.git("add", "-A", cwd=seed)
        self.git("commit", "-qm", "seed", cwd=seed)
        self.git("remote", "add", "origin", str(self.origin), cwd=seed)
        self.git("push", "-q", "origin", "main", cwd=seed)

    def _clone(self, name: str) -> Path:
        path = self.root / name
        self.git("clone", "-q", str(self.origin), str(path), cwd=self.root)
        self.git("config", "user.email", f"{name}@example.com", cwd=path)
        self.git("config", "user.name", name, cwd=path)
        return path

    def discovery_pushes_new_source(self, *, broken: bool = False) -> None:
        """discover-sources.yml：用真实 append_source_entries 追加一条新源并推送到 main。"""
        if broken:
            text = (self.disc / "config" / "sources.yaml").read_text(encoding="utf-8")
            (self.disc / "config" / "sources.yaml").write_text(
                text + '- url: "https://example.com/unclosed.txt\n', encoding="utf-8"
            )
        else:
            code = (
                "import datetime, sys\n"
                f"sys.path.insert(0, {str(self.disc)!r})\n"
                "from core.discovery import AcceptedSource, append_source_entries, build_source_entry\n"
                "text = open('config/sources.yaml', encoding='utf-8').read()\n"
                f"entry = build_source_entry(AcceptedSource(url={NEW_URL!r}, name='discovered', parsed_nodes=12,"
                " new_nodes=7, sample_size=4, sample_passed=4), datetime.date(2026, 12, 21))\n"
                "open('config/sources.yaml', 'w', encoding='utf-8').write(append_source_entries(text, [entry]))\n"
            )
            self.python(code, cwd=self.disc)
            (self.disc / "output" / "source_discovery_log.json").write_text(
                f'[{{"url": "{NEW_URL}", "action": "added"}}]\n', encoding="utf-8"
            )
        self.git("add", "-A", cwd=self.disc)
        self.git("commit", "-qm", "chore(sources): discover", cwd=self.disc)
        self.git("push", "-q", "origin", "HEAD:main", cwd=self.disc)

    def upstream_pushes_readme(self, text: str = "# nodes\n\nupstream readme\n") -> None:
        """上游同时改了 README.md，让一轮里 README 与配置两处都冲突。"""
        (self.disc / "README.md").write_text(text, encoding="utf-8")
        self.git("add", "-A", cwd=self.disc)
        self.git("commit", "-qm", "docs: upstream readme", cwd=self.disc)
        self.git("push", "-q", "origin", "HEAD:main", cwd=self.disc)

    def update_round(self, dead_urls: set[str], *, stats: str = '{"round": "new"}') -> None:
        """update.yml 跑完流水线后的现场：审计禁用写回 + 产物落盘，尚未提交。"""
        code = (
            "import sys\n"
            f"sys.path.insert(0, {str(self.upd)!r})\n"
            "from tools.audit_sources import disable_dead_sources\n"
            f"print('disabled', disable_dead_sources('config/sources.yaml', {sorted(dead_urls)!r}))\n"
        )
        self.python(code, cwd=self.upd)
        (self.upd / "output" / "stats.json").write_text(stats + "\n", encoding="utf-8")
        (self.upd / "output" / "verified.txt").write_text("new-nodes\n", encoding="utf-8")

    def upstream_renames_source(self, old_url: str, new_url: str) -> None:
        """上游（维护者）改了一条源的 URL，并同时改了产物：这一轮冲突只会落在 output/。"""
        path = self.disc / "config" / "sources.yaml"
        text = path.read_text(encoding="utf-8")
        if old_url not in text:
            raise AssertionError(f"种子配置里没有 {old_url}")
        path.write_text(text.replace(old_url, new_url), encoding="utf-8")
        (self.disc / "output" / "stats.json").write_text('{"round": "upstream"}\n', encoding="utf-8")
        self.git("add", "-A", cwd=self.disc)
        self.git("commit", "-qm", "chore(sources): rename", cwd=self.disc)
        self.git("push", "-q", "origin", "HEAD:main", cwd=self.disc)

    def origin_main_sha(self) -> str:
        return self.git("rev-parse", "main", cwd=self.origin).stdout.strip()

    def reject_next_push(self, *, advance_with_source: str | None = None) -> None:
        """让 origin 拒绝一次推送；给了 URL 时，拒绝的同时让 origin/main 前进一条源。

        只拒绝不推进的话，重试拿到的是同一份上游快照，即使重试复用过期快照也测不出来。
        """
        hook = self.origin / "hooks" / "pre-receive"
        marker = self.root / "push-rejected-once"
        advance = ""
        if advance_with_source is not None:
            origin = str(self.origin)
            lines = [
                # pre-receive 跑在 quarantine 环境里，默认禁止动 ref；这里要写 origin 自己的对象库
                'unset GIT_QUARANTINE_PATH GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES',
                'TMP=$(mktemp -d)',
                f'git --git-dir="{origin}" show main:config/sources.yaml > "$TMP/sources.yaml"',
                f'printf -- "- url: {advance_with_source}\\n  name: late\\n  kind: url\\n" >> "$TMP/sources.yaml"',
                f'BLOB=$(git --git-dir="{origin}" hash-object -w "$TMP/sources.yaml")',
                f'GIT_INDEX_FILE="$TMP/index" git --git-dir="{origin}" read-tree main',
                'GIT_INDEX_FILE="$TMP/index" git --git-dir="' + origin
                + '" update-index --cacheinfo 100644,"$BLOB",config/sources.yaml',
                f'TREE=$(GIT_INDEX_FILE="$TMP/index" git --git-dir="{origin}" write-tree)',
                f'OLD=$(git --git-dir="{origin}" rev-parse main)',
                'NEW=$(echo "chore(sources): late"'
                ' | GIT_AUTHOR_NAME=late GIT_AUTHOR_EMAIL=late@example.com'
                ' GIT_COMMITTER_NAME=late GIT_COMMITTER_EMAIL=late@example.com'
                f' git --git-dir="{origin}" commit-tree "$TREE" -p "$OLD")',
                f'git --git-dir="{origin}" update-ref refs/heads/main "$NEW"',
                'rm -rf "$TMP"',
            ]
            advance = "\n".join(lines) + "\n"
        hook.write_text(
            "#!/bin/sh\n"
            f'if [ -f "{marker}" ]; then exit 0; fi\n'
            f'touch "{marker}"\n'
            f"{advance}"
            'echo "simulated non-fast-forward" >&2\n'
            "exit 1\n",
            encoding="utf-8",
        )
        hook.chmod(0o755)

    def run_commit_push(self) -> subprocess.CompletedProcess[str]:
        script = self.root / "commit_push.sh"
        script.write_text(commit_push_block(), encoding="utf-8")
        # GitHub 的默认 shell 是 `bash -e {0}`，与线上执行方式一致
        return subprocess.run(["bash", "-e", str(script)], cwd=self.upd, env=self.env, capture_output=True, text=True)

    def remote_main(self, path: str) -> str:
        return self.git("show", f"main:{path}", cwd=self.origin).stdout

    def remote_entries(self) -> list[dict[str, Any]]:
        payload = yaml.safe_load(self.remote_main("config/sources.yaml"))
        return payload["sources"]


class CommitPushConcurrencyTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="update-concurrency-")
        self.sandbox = WorkflowSandbox(Path(self._tmp.name))

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_keeps_sources_added_upstream_and_applies_auto_disable(self) -> None:
        """并发追加的新源不能丢，本轮的自动禁用写回也不能丢。"""
        self.sandbox.discovery_pushes_new_source()
        # 末尾的源被判死：本轮改动与上游追加落在同一处，旧写法在这里静默丢源
        self.sandbox.update_round({TAIL_URL})

        result = self.sandbox.run_commit_push()

        self.assertEqual(result.returncode, 0, f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}")
        entries: dict[str, dict[str, Any]] = {entry["url"]: entry for entry in self.sandbox.remote_entries()}
        self.assertIn(NEW_URL, entries, f"上游新增的源被丢了：{sorted(entries)}\nstdout:\n{result.stdout}")
        self.assertEqual(entries[NEW_URL]["name"], "discovered")
        self.assertEqual(str(entries[NEW_URL]["discovered"]), "2026-12-21")
        self.assertIs(entries[TAIL_URL]["enabled"], False, "本轮的自动禁用没有写回")
        self.assertNotIn("enabled", entries[ALIVE_URL])
        self.assertNotIn("enabled", entries[DEAD_URL])

    def test_keeps_discovery_log_and_round_outputs(self) -> None:
        """conflict 解决只针对 config/sources.yaml，产物与发现日志都不能被覆盖。"""
        self.sandbox.discovery_pushes_new_source()
        self.sandbox.update_round({TAIL_URL})

        result = self.sandbox.run_commit_push()

        self.assertEqual(result.returncode, 0, f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}")
        self.assertIn(NEW_URL, self.sandbox.remote_main("output/source_discovery_log.json"))
        self.assertEqual(self.sandbox.remote_main("output/stats.json").strip(), '{"round": "new"}')

    def test_resolves_readme_and_config_conflicts_in_one_round(self) -> None:
        """一轮里 README 与配置两处冲突：README 取 CI 版本，配置按语义合并。"""
        self.sandbox.discovery_pushes_new_source()
        self.sandbox.upstream_pushes_readme()
        self.sandbox.update_round({TAIL_URL})
        (self.sandbox.upd / "README.md").write_text("# nodes\n\nround readme\n", encoding="utf-8")

        result = self.sandbox.run_commit_push()

        self.assertEqual(result.returncode, 0, f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}")
        self.assertEqual(self.sandbox.remote_main("README.md"), "# nodes\n\nround readme\n")
        entries: dict[str, dict[str, Any]] = {entry["url"]: entry for entry in self.sandbox.remote_entries()}
        self.assertIn(NEW_URL, entries)
        self.assertIs(entries[TAIL_URL]["enabled"], False)
        self.assertNotIn("<<<<<<<", self.sandbox.remote_main("config/sources.yaml"))

    def test_pushes_round_outputs_without_concurrent_change(self) -> None:
        """没有并发改动时行为不变：产物与禁用写回照常推送。"""
        self.sandbox.update_round({DEAD_URL})

        result = self.sandbox.run_commit_push()

        self.assertEqual(result.returncode, 0, f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}")
        entries = {entry["url"]: entry for entry in self.sandbox.remote_entries()}
        self.assertIs(entries[DEAD_URL]["enabled"], False)
        self.assertEqual(self.sandbox.remote_main("output/stats.json").strip(), '{"round": "new"}')

    def test_retries_when_push_is_rejected(self) -> None:
        """推送被拒（上游又前进）时要重取快照重试，而不是把这一轮丢掉。"""
        self.sandbox.discovery_pushes_new_source()
        self.sandbox.reject_next_push()
        self.sandbox.update_round({TAIL_URL})

        result = self.sandbox.run_commit_push()

        self.assertEqual(result.returncode, 0, f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}")
        self.assertIn("重新取快照重试", result.stdout)
        entries: dict[str, dict[str, Any]] = {entry["url"]: entry for entry in self.sandbox.remote_entries()}
        self.assertIn(NEW_URL, entries)
        self.assertIs(entries[TAIL_URL]["enabled"], False)

    def test_retry_keeps_source_pushed_after_first_rebase(self) -> None:
        """第一次 rebase 后、push 前上游又前进：重试要重取快照，新增源与本轮停用都保留。"""
        self.sandbox.update_round({TAIL_URL})
        self.sandbox.reject_next_push(advance_with_source=LATE_URL)

        result = self.sandbox.run_commit_push()

        self.assertEqual(result.returncode, 0, f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}")
        self.assertIn("重新取快照重试", result.stdout)
        entries: dict[str, dict[str, Any]] = {entry["url"]: entry for entry in self.sandbox.remote_entries()}
        self.assertIn(LATE_URL, entries)
        self.assertNotIn("enabled", entries[LATE_URL])
        self.assertIs(entries[TAIL_URL]["enabled"], False)

    def test_refuses_when_product_conflict_hides_bad_config_merge(self) -> None:
        """只有产物冲突时，git 会把「停用旧 URL」干净地贴到上游改名后的新 URL 上；推送前必须拦住。"""
        self.sandbox.upstream_renames_source(DEAD_URL, "https://example.com/renamed.txt")
        upstream_head = self.sandbox.origin_main_sha()
        self.sandbox.update_round({DEAD_URL})

        result = self.sandbox.run_commit_push()

        self.assertNotEqual(result.returncode, 0, f"应当拒绝推送：\nstdout:\n{result.stdout}")
        self.assertIn("对不上，拒绝推送", result.stdout)
        self.assertEqual(self.sandbox.origin_main_sha(), upstream_head, "默认分支不应被这次错误合入推动")

    def test_unreadable_upstream_config_fails_closed(self) -> None:
        """上游配置解析不了时中止本轮推送，不静默推一份丢掉上游内容的配置。"""
        self.sandbox.discovery_pushes_new_source(broken=True)
        upstream_head = self.sandbox.git("rev-parse", "main", cwd=self.sandbox.origin).stdout.strip()
        self.sandbox.update_round({TAIL_URL})

        result = self.sandbox.run_commit_push()

        self.assertNotEqual(result.returncode, 0, f"应当失败退出：\nstdout:\n{result.stdout}")
        self.assertEqual(self.sandbox.git("rev-parse", "main", cwd=self.sandbox.origin).stdout.strip(), upstream_head)


if __name__ == "__main__":
    unittest.main()
