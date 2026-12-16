#!/usr/bin/env python3
"""客户端校验门禁：确保产物能被真实客户端加载，且 .urls 可无损回读。

退出码 0 表示全部通过；1 表示存在校验失败或文件缺失。
"""
from __future__ import annotations

import argparse
import base64
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.generator import write_outputs
from core.parser import parse_content


def _run(cmd: list[str], timeout: int = 300) -> tuple[int, str]:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except FileNotFoundError:
        return 127, f"binary not found: {cmd[0]}"
    except subprocess.TimeoutExpired:
        return 124, f"timeout after {timeout}s: {' '.join(cmd)}"
    output = (proc.stdout + proc.stderr).strip()
    return proc.returncode, output


def _tail(text: str, lines: int = 3) -> str:
    return "\n".join(text.splitlines()[-lines:])


def validate_prefix(
    output_dir: Path,
    prefix: str,
    sing_box: str,
    mihomo: str,
    mihomo_home: str,
) -> list[str]:
    errors: list[str] = []
    json_path = output_dir / f"{prefix}.json"
    yaml_path = output_dir / f"{prefix}.yaml"
    urls_path = output_dir / f"{prefix}.urls"
    txt_path = output_dir / f"{prefix}.txt"

    if not json_path.exists():
        errors.append(f"{prefix}: missing {json_path.name}")
    else:
        rc, out = _run([sing_box, "check", "-c", str(json_path)])
        if rc != 0:
            errors.append(f"{prefix}: sing-box check failed (rc={rc}): {_tail(out)}")
        else:
            print(f"[ok] {prefix}.json sing-box check")

    if not yaml_path.exists():
        errors.append(f"{prefix}: missing {yaml_path.name}")
    else:
        rc, out = _run([mihomo, "-t", "-f", str(yaml_path), "-d", mihomo_home])
        if rc != 0:
            errors.append(f"{prefix}: mihomo -t failed (rc={rc}): {_tail(out)}")
        else:
            print(f"[ok] {prefix}.yaml mihomo -t")

    if not urls_path.exists():
        errors.append(f"{prefix}: missing {urls_path.name}")
    else:
        lines = [line.strip() for line in urls_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        bad: list[str] = []
        for line in lines:
            parsed = parse_content(line)
            if len(parsed) != 1:
                bad.append(line)
                if len(bad) >= 3:
                    break
        if bad:
            errors.append(f"{prefix}: {len(bad)}+ unreadable lines in {urls_path.name}, e.g. {bad[0][:160]}")
        elif txt_path.exists():
            raw = txt_path.read_text(encoding="utf-8").strip()
            try:
                decoded = base64.b64decode(raw + "=" * ((4 - len(raw) % 4) % 4)).decode("utf-8")
            except Exception as exc:
                decoded = ""
                errors.append(f"{prefix}: invalid base64 in {txt_path.name}: {exc}")
            txt_lines = [line.strip() for line in decoded.splitlines() if line.strip()]
            if txt_lines != lines:
                errors.append(f"{prefix}: {txt_path.name} lines differ from {urls_path.name}")
            elif not errors:
                print(f"[ok] {prefix}.urls roundtrip ({len(lines)} nodes)")
        else:
            errors.append(f"{prefix}: missing {txt_path.name}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, help="目录：包含 {prefix}.json/.yaml/.urls")
    parser.add_argument("--prefixes", nargs="+", default=["verified", "global", "all"])
    parser.add_argument("--sing-box", default="./sing-box")
    parser.add_argument("--mihomo", default="./mihomo")
    parser.add_argument("--mihomo-home", default="", help="mihomo -d 数据目录（复用 geodata 缓存）")
    parser.add_argument("--generate-from-clash", default="", help="先用真实 Clash YAML 生成全部前缀再校验")
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    home = args.mihomo_home or tempfile.mkdtemp(prefix="mihomo-home-")
    Path(home).mkdir(parents=True, exist_ok=True)

    if args.generate_from_clash:
        source = Path(args.generate_from_clash)
        if not source.exists():
            print(f"source not found: {source}", file=sys.stderr)
            return 1
        nodes = parse_content(source.read_text(encoding="utf-8"))
        if not nodes:
            print(f"no nodes parsed from {source}", file=sys.stderr)
            return 1
        write_outputs(nodes, str(output_dir), prefix="all", repo_path="o/r")
        write_outputs(nodes[:300], str(output_dir), prefix="verified", repo_path="o/r")
        write_outputs(nodes[300:600], str(output_dir), prefix="global", repo_path="o/r")
        print(f"[ok] generated real-data outputs from {source} ({len(nodes)} nodes)")

    sing_box = shutil.which(args.sing_box) or args.sing_box
    mihomo = shutil.which(args.mihomo) or args.mihomo
    if not Path(sing_box).exists():
        print(f"sing-box binary not found: {args.sing_box}", file=sys.stderr)
        return 1
    if not Path(mihomo).exists():
        print(f"mihomo binary not found: {args.mihomo}", file=sys.stderr)
        return 1

    errors: list[str] = []
    for prefix in args.prefixes:
        errors.extend(validate_prefix(output_dir, prefix, str(sing_box), str(mihomo), home))

    if errors:
        print("\nFAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("all client validation checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
