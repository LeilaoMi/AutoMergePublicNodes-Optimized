"""SonarCloud S8707/S8701/S8705 收口后的行为回归：命令行路径与命令只允许固定基准目录。"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.path_safety import UnsafePathError, confine_path, confine_prefix


class PathSafetyTests(unittest.TestCase):
    def test_confine_path_accepts_cwd_and_temp_and_rejects_outside(self) -> None:
        self.assertEqual(confine_path("README.md"), (Path.cwd() / "README.md").resolve())
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(confine_path(d), Path(d).resolve())
            sub = Path(d) / "sub"
            sub.mkdir()
            self.assertEqual(confine_path(sub / ".."), Path(d).resolve())
        with self.assertRaises(UnsafePathError):
            confine_path("/etc/passwd")
        with self.assertRaises(UnsafePathError):
            confine_path("../outside")

    def test_confine_path_executable_requires_x_bit(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            tool = Path(d) / "tool"
            tool.write_text("#!/bin/sh\n", encoding="utf-8")
            tool.chmod(0o644)
            with self.assertRaises(UnsafePathError):
                confine_path(tool, must_exist=True, executable=True)
            tool.chmod(0o755)
            self.assertEqual(confine_path(tool, must_exist=True, executable=True), tool.resolve())

    def test_confine_prefix_rejects_path_segments(self) -> None:
        self.assertEqual(confine_prefix("verified"), "verified")
        for bad in ("", "../all", "a/b", "a.b", "all\n", "a b"):
            with self.assertRaises(UnsafePathError):
                confine_prefix(bad)


class ToolBoundaryTests(unittest.TestCase):
    def test_validate_prefix_rejects_outside_output_dir_and_bad_prefix(self) -> None:
        from tools.validate_outputs import validate_prefix

        with self.assertRaises(UnsafePathError):
            validate_prefix(Path("/etc"), "all", "/bin/sh", "/bin/sh", tempfile.gettempdir())
        with self.assertRaises(UnsafePathError):
            validate_prefix(Path(tempfile.gettempdir()), "../etc", "/bin/sh", "/bin/sh", tempfile.gettempdir())

    def test_confined_command_allowlist(self) -> None:
        from tools.validate_outputs import _confined_command

        with tempfile.TemporaryDirectory() as d:
            tool = Path(d) / "fake"
            tool.write_text("#!/bin/sh\n", encoding="utf-8")
            tool.chmod(0o755)
            config = Path(d) / "x.json"
            config.write_text("{}", encoding="utf-8")
            self.assertEqual(
                _confined_command([str(tool), "check", "-c", str(config)]),
                [str(tool.resolve()), "check", "-c", str(config.resolve())],
            )
            with self.assertRaises(UnsafePathError):
                _confined_command([str(tool), "--evil", str(config)])
            with self.assertRaises(UnsafePathError):
                _confined_command(["/nonexistent-tool", "check", str(config)])

    def test_update_readme_stats_refuses_outside_root(self) -> None:
        from core.readme_updater import update_readme_stats

        self.assertFalse(update_readme_stats("/etc/hosts", {"timestamp": "x"}))

    def test_regenerate_output_refuses_outside_paths(self) -> None:
        from core.generator import regenerate_output_from_yaml

        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(UnsafePathError):
                regenerate_output_from_yaml("/etc/hosts", d, "verified", repo_path="o/r")
            yaml_path = Path(d) / "verified.yaml"
            yaml_path.write_text("proxies: []\n", encoding="utf-8")
            with self.assertRaises(UnsafePathError):
                regenerate_output_from_yaml(str(yaml_path), "/etc", "verified", repo_path="o/r")

    def test_regenerate_preserved_refuses_outside_output_dir(self) -> None:
        from tools.regenerate_preserved_outputs import regenerate_preserved

        with self.assertRaises(UnsafePathError):
            regenerate_preserved("/etc")


if __name__ == "__main__":
    unittest.main()
