#!/usr/bin/env python3
"""保留的旧产物在门禁前从保留的 .yaml 用当前 parser + generator 重新生成。"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.generator import regenerate_output_from_yaml

PRESERVABLE_PREFIXES = ("verified", "global")


def _preserved_prefixes(output_dir: Path) -> list[str]:
    try:
        data = json.loads((output_dir / "stats.json").read_text(encoding="utf-8"))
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


def regenerate_preserved(output_dir: str, repo_path: str | None = None, branch: str = "main") -> dict[str, int]:
    out_dir = Path(output_dir)
    result: dict[str, int] = {}
    for prefix in _preserved_prefixes(out_dir):
        yaml_path = out_dir / f"{prefix}.yaml"
        if not yaml_path.exists():
            raise FileNotFoundError(f"preserved yaml not found: {yaml_path}")
        result[prefix] = regenerate_output_from_yaml(
            str(yaml_path), str(out_dir), prefix, repo_path=repo_path, branch=branch,
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="output")
    parser.add_argument("--repo-path", default=None)
    parser.add_argument("--branch", default="main")
    args = parser.parse_args()
    try:
        result = regenerate_preserved(args.output_dir, args.repo_path, args.branch)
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
