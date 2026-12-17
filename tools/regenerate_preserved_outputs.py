#!/usr/bin/env python3
"""保留的旧产物在门禁前从保留的 .yaml 用当前 parser + generator 重新生成。"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.generator import atomic_write, regenerate_output_from_yaml
from core.path_safety import UnsafePathError, confine_path
from core.readme_updater import update_readme_stats
from core.stats import build_trend_alerts

PRESERVABLE_PREFIXES = ("verified", "global")


def _read_confined_text(path: Path) -> str:
    """读取允许目录内的文件；命令行传入的目录先经 confine_path 收口。"""
    return confine_path(path).read_text(encoding="utf-8")


def _preserved_prefixes(output_dir: Path) -> list[str]:
    try:
        data = json.loads(_read_confined_text(output_dir / "stats.json"))
    except (OSError, ValueError):
        return []
    guard = data.get("output_guard") or {}
    if not isinstance(guard, dict):
        return []
    prefixes: list[str] = []
    for prefix in PRESERVABLE_PREFIXES:
        entry = guard.get(prefix) or {}
        if isinstance(entry, dict) and entry.get("preserved"):
            prefixes.append(prefix)
    return prefixes


def _sync_preserved_stats(out_dir: Path, result: dict[str, int], readme_path: str | None = None) -> list[str]:
    out_dir = confine_path(out_dir)
    stats_path = out_dir / "stats.json"
    try:
        stats = json.loads(_read_confined_text(stats_path))
    except (OSError, ValueError):
        return []
    if not isinstance(stats, dict):
        return []
    changed: list[str] = []
    for prefix, count in result.items():
        key = f"nodes_{prefix}_output"
        if stats.get(key) != count:
            stats[key] = count
            guard = stats.get("output_guard")
            if isinstance(guard, dict) and isinstance(guard.get(prefix), dict):
                guard[prefix]["rebuilt_count"] = count
            changed.append(f"{key}={count}")
    if not changed:
        return []
    atomic_write(str(stats_path), json.dumps(stats, ensure_ascii=False, indent=2))
    _sync_latest_trend_run(out_dir, stats, result)
    if readme_path is None:
        readme_path = str(out_dir.parent / "README.md")
    if readme_path:
        try:
            readme = confine_path(readme_path)
        except UnsafePathError:
            readme = None
        if readme is not None and readme.is_file():
            update_readme_stats(str(readme), stats)
    return changed


def _sync_latest_trend_run(out_dir: Path, stats: dict[str, object], result: dict[str, int]) -> None:
    path = confine_path(out_dir) / "trend_history.json"
    try:
        trend = json.loads(_read_confined_text(path))
    except (OSError, ValueError):
        return
    if not isinstance(trend, dict) or not isinstance(trend.get("runs"), list) or not trend["runs"]:
        return
    last = trend["runs"][-1]
    if not isinstance(last, dict) or last.get("timestamp") != stats.get("timestamp"):
        return
    for prefix, count in result.items():
        last[f"nodes_{prefix}_output"] = count
    if isinstance(stats.get("output_guard"), dict):
        last["output_guard"] = stats["output_guard"]
    trend["alerts"] = build_trend_alerts(trend["runs"])
    atomic_write(str(path), json.dumps(trend, ensure_ascii=False, indent=2))


def regenerate_preserved(
    output_dir: str,
    repo_path: str | None = None,
    branch: str = "main",
    readme_path: str | None = None,
) -> dict[str, int]:
    out_dir = confine_path(output_dir)
    if readme_path is not None:
        readme_path = str(confine_path(readme_path))
    result: dict[str, int] = {}
    for prefix in _preserved_prefixes(out_dir):
        yaml_path = out_dir / f"{prefix}.yaml"
        if not yaml_path.exists():
            raise FileNotFoundError(f"preserved yaml not found: {yaml_path}")
        result[prefix] = regenerate_output_from_yaml(
            str(yaml_path), str(out_dir), prefix, repo_path=repo_path, branch=branch,
        )
    if result:
        changed = _sync_preserved_stats(out_dir, result, readme_path)
        if changed:
            print(f"[ok] synced preserved stats: {', '.join(changed)}")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="output")
    parser.add_argument("--repo-path", default=None)
    parser.add_argument("--branch", default="main")
    parser.add_argument("--readme", default=None, help="README 路径（默认 output 的上一级 README.md）")
    args = parser.parse_args()
    try:
        result = regenerate_preserved(args.output_dir, args.repo_path, args.branch, args.readme)
    except Exception as exc:
        print(f"regenerate preserved outputs failed: {exc}", file=sys.stderr)
        return 1
    if not result:
        print("[ok] no preserved outputs to regenerate")
    else:
        for prefix, count in result.items():
            print(f"[ok] regenerated preserved {prefix} from {prefix}.yaml ({count} nodes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
