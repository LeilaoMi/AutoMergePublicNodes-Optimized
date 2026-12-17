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
import threading
import time
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.generator import node_to_url, write_outputs
from core.parser import Node, header_host, parse_content
from core.path_safety import UnsafePathError, confine_path, confine_prefix

# 校验命令里允许出现的固定子命令与选项；其余非选项参数一律按路径收口。
_ALLOWED_COMMAND_TOKENS = frozenset({"-c", "-f", "-d", "-t", "check", "run"})


def _confined_command(cmd: list[str]) -> list[str]:
    """可执行文件与路径参数限定在固定基准目录内，选项只放行代码里的固定集合。"""
    if not cmd:
        raise UnsafePathError("空命令")
    safe = [str(confine_path(cmd[0], must_exist=True, executable=True))]
    for arg in cmd[1:]:
        if arg in _ALLOWED_COMMAND_TOKENS:
            safe.append(arg)
        elif arg.startswith("-"):
            raise UnsafePathError(f"不允许的命令选项：{arg}")
        else:
            safe.append(str(confine_path(arg, must_exist=True)))
    return safe


def _run(cmd: list[str], timeout: int = 300) -> tuple[int, str]:
    try:
        safe_cmd = _confined_command(cmd)
    except UnsafePathError as exc:
        return 127, str(exc)
    try:
        proc = subprocess.run(safe_cmd, capture_output=True, text=True, timeout=timeout)
    except FileNotFoundError:
        return 127, f"binary not found: {cmd[0]}"
    except subprocess.TimeoutExpired:
        return 124, f"timeout after {timeout}s: {' '.join(cmd)}"
    output = (proc.stdout + proc.stderr).strip()
    return proc.returncode, output


def _tail(text: str, lines: int = 3) -> str:
    return "\n".join(text.splitlines()[-lines:])


def _smoke_run_singbox(sing_box: str, json_path: str, timeout: float = 4.0) -> tuple[bool, str]:
    """实际启动 sing-box，确认出现 started 且没有 FATAL；超时后回收进程。"""
    try:
        safe_cmd = _confined_command([sing_box, "run", "-c", str(json_path)])
    except UnsafePathError as exc:
        return False, str(exc)
    try:
        proc = subprocess.Popen(
            safe_cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
    except OSError as exc:
        return False, str(exc)
    lines: list[str] = []

    def _read() -> None:
        assert proc.stdout is not None
        for line in proc.stdout:
            lines.append(line)

    reader = threading.Thread(target=_read, daemon=True)
    reader.start()
    deadline = time.monotonic() + timeout
    started = False
    fatal = False
    while time.monotonic() < deadline:
        text = "".join(lines)
        if "FATAL" in text:
            fatal = True
            break
        if "sing-box started" in text:
            started = True
            break
        if proc.poll() is not None:
            break
        time.sleep(0.05)
    if proc.poll() is None:
        proc.terminate()
        try:
            proc.wait(timeout=1)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
    reader.join(timeout=1)
    if proc.stdout is not None:
        proc.stdout.close()
    out = "".join(lines).strip()
    if fatal or "FATAL" in out:
        return False, out
    if started and "sing-box started" in out:
        return True, out
    return False, out or f"sing-box exited before startup (rc={proc.returncode})"


def _node_key_fields(node: Node) -> dict[str, Any]:
    """回读比对用的规范化关键字段：凭据、TLS/insecure、transport。"""
    r = node.raw or {}
    fields: dict[str, Any] = {
        "type": node.type,
        "server": node.server,
        "port": node.server_port,
    }
    t = node.type
    if t in ("vmess", "vless", "tuic"):
        fields["uuid"] = str(r.get("uuid", ""))
    if t == "vmess":
        fields["security"] = str(r.get("security", "auto"))
        fields["alter_id"] = int(r.get("alter_id", 0) or 0)
    if t == "vless":
        fields["flow"] = str(r.get("flow", "") or "")
    if t in ("trojan", "shadowsocks", "hysteria", "hysteria2", "anytls", "shadowsocksr"):
        fields["password"] = str(r.get("password", "") or "")
    if t == "hysteria":
        fields["auth_str"] = str(r.get("auth_str", "") or "")
        fields["up_mbps"] = r.get("up_mbps", 10)
        fields["down_mbps"] = r.get("down_mbps", 50)
    if t == "shadowsocks":
        fields["method"] = str(r.get("method", ""))
        if r.get("plugin"):
            fields["plugin"] = str(r.get("plugin"))
            fields["plugin_opts"] = str(r.get("plugin_opts", "") or "")
    if t == "shadowsocksr":
        fields["method"] = str(r.get("method", ""))
        fields["protocol"] = str(r.get("protocol", "origin"))
        fields["obfs"] = str(r.get("obfs", "plain"))
        fields["protocol_param"] = str(r.get("protocol_param", "") or "")
        fields["obfs_param"] = str(r.get("obfs_param", "") or "")
    if t == "hysteria2" and isinstance(r.get("obfs"), dict):
        fields["obfs_type"] = str(r["obfs"].get("type", ""))
        fields["obfs_password"] = str(r["obfs"].get("password", ""))
    if t == "tuic":
        fields["password"] = str(r.get("password", "") or "")
        fields["congestion_control"] = str(r.get("congestion_control", "bbr"))
    if t in ("socks", "http"):
        fields["username"] = str(r.get("username", "") or "")
        fields["password"] = str(r.get("password", "") or "")

    tls = r.get("tls") if isinstance(r.get("tls"), dict) else None
    if tls and tls.get("enabled"):
        fields["tls_enabled"] = True
        fields["server_name"] = str(tls.get("server_name", "") or "")
        fields["insecure"] = bool(tls.get("insecure", False))
        if tls.get("alpn"):
            alpn = tls.get("alpn")
            fields["alpn"] = list(alpn) if isinstance(alpn, list) else [str(alpn)]
        reality = tls.get("reality")
        if isinstance(reality, dict):
            fields["reality_pbk"] = str(reality.get("public_key", "") or "")
            fields["reality_sid"] = str(reality.get("short_id", "") or "")
        utls = tls.get("utls")
        fp = utls.get("fingerprint") if isinstance(utls, dict) else ""
        if fp:
            fields["utls"] = str(fp)
    else:
        fields["tls_enabled"] = False

    tp = r.get("transport") if isinstance(r.get("transport"), dict) else None
    if tp and tp.get("type"):
        tp_type = tp.get("type")
        if tp_type == "h2":
            hosts = list(tp.get("host") or []) or [node.server]
            fields["transport"] = ["h2", str(tp.get("path", "/") or "/"), hosts]
        elif tp_type == "http":
            fields["transport"] = [
                "http",
                str(tp.get("path", "/") or "/"),
                list(tp.get("host") or []),
                str(tp.get("method", "") or ""),
                tp.get("headers") or {},
            ]
        elif tp_type == "ws":
            fields["transport"] = ["ws", str(tp.get("path", "/") or "/"), header_host(tp.get("headers"))]
        elif tp_type == "grpc":
            fields["transport"] = ["grpc", str(tp.get("service_name", "") or "")]
        elif tp_type == "httpupgrade":
            host = tp.get("host") or header_host(tp.get("headers"))
            fields["transport"] = ["httpupgrade", str(tp.get("path", "/") or "/"), str(host or "")]
        else:
            fields["transport"] = [str(tp_type), tp]
    return fields


def _compare_node_fields(expected: Node, actual: Node) -> list[str]:
    a = _node_key_fields(expected)
    b = _node_key_fields(actual)
    diffs: list[str] = []
    for key in sorted(set(a) | set(b)):
        left, right = a.get(key), b.get(key)
        if key in ("server", "server_name") and isinstance(left, str) and isinstance(right, str):
            # URL 回读时主机名会统一成小写，大小写不同不算字段丢失
            if left.lower() != right.lower():
                diffs.append(f"{key}: expected {left!r}, got {right!r}")
            continue
        if left != right:
            diffs.append(f"{key}: expected {left!r}, got {right!r}")
    return diffs


def _validate_expected_fields(
    prefix: str,
    expected_nodes: list[Node],
    parsed_nodes: list[Node],
) -> list[str]:
    errors: list[str] = []
    expected_urls = [n for n in expected_nodes if node_to_url(n)]
    if len(parsed_nodes) != len(expected_urls):
        return [f"{prefix}: urls node count mismatch: expected {len(expected_urls)}, got {len(parsed_nodes)}"]
    for idx, (expected, actual) in enumerate(zip(expected_urls, parsed_nodes)):
        diffs = _compare_node_fields(expected, actual)
        if diffs:
            errors.append(f"{prefix}: urls field mismatch at #{idx} ({expected.tag}): {'; '.join(diffs)}")
            if len(errors) >= 3:
                break
    return errors


def validate_prefix(
    output_dir: Path,
    prefix: str,
    sing_box: str,
    mihomo: str,
    mihomo_home: str,
    expected_nodes: list[Node] | None = None,
) -> list[str]:
    errors: list[str] = []
    out_dir = confine_path(output_dir)
    safe_prefix = confine_prefix(prefix)
    sing_box = str(confine_path(sing_box, must_exist=True, executable=True))
    mihomo = str(confine_path(mihomo, must_exist=True, executable=True))
    mihomo_home = str(confine_path(mihomo_home, must_exist=True))
    json_path = confine_path(out_dir / f"{safe_prefix}.json")
    yaml_path = confine_path(out_dir / f"{safe_prefix}.yaml")
    urls_path = confine_path(out_dir / f"{safe_prefix}.urls")
    txt_path = confine_path(out_dir / f"{safe_prefix}.txt")

    if not json_path.exists():
        errors.append(f"{prefix}: missing {json_path.name}")
    else:
        rc, out = _run([sing_box, "check", "-c", str(json_path)])
        if rc != 0:
            errors.append(f"{prefix}: sing-box check failed (rc={rc}): {_tail(out)}")
        else:
            print(f"[ok] {prefix}.json sing-box check")
            smoke_ok, smoke_out = _smoke_run_singbox(sing_box, str(json_path))
            if not smoke_ok:
                errors.append(f"{prefix}: sing-box run smoke failed: {_tail(smoke_out)}")
            else:
                print(f"[ok] {prefix}.json sing-box run smoke")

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
        urls_text = urls_path.read_text(encoding="utf-8")
        lines = [line.strip() for line in urls_text.splitlines() if line.strip()]
        bad: list[str] = []
        parsed_nodes: list[Node] = []
        for line in lines:
            parsed = parse_content(line)
            if len(parsed) != 1:
                bad.append(line)
                if len(bad) >= 3:
                    break
            else:
                parsed_nodes.append(parsed[0])
        if bad:
            errors.append(f"{prefix}: {len(bad)}+ unreadable lines in {urls_path.name}, e.g. {bad[0][:160]}")
        else:
            if expected_nodes is not None:
                errors.extend(_validate_expected_fields(prefix, expected_nodes, parsed_nodes))
            if txt_path.exists():
                txt_text = txt_path.read_text(encoding="utf-8")
                raw = txt_text.strip()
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

    try:
        output_dir = confine_path(args.output_dir)
        home_path = (confine_path(args.mihomo_home) if args.mihomo_home
                     else Path(tempfile.mkdtemp(prefix="mihomo-home-")))
        source = (confine_path(args.generate_from_clash, must_exist=True)
                  if args.generate_from_clash else None)
    except UnsafePathError as exc:
        print(f"invalid path: {exc}", file=sys.stderr)
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    home_path.mkdir(parents=True, exist_ok=True)
    home = str(home_path)

    expected_by_prefix: dict[str, list[Node]] = {}
    if source is not None:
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
        expected_by_prefix = {"all": nodes, "verified": nodes[:300], "global": nodes[300:600]}
        print(f"[ok] generated real-data outputs from {source} ({len(nodes)} nodes)")

    sing_box = shutil.which(args.sing_box) or args.sing_box
    mihomo = shutil.which(args.mihomo) or args.mihomo
    if not Path(sing_box).exists():
        print(f"sing-box binary not found: {args.sing_box}", file=sys.stderr)
        return 1
    if not Path(mihomo).exists():
        print(f"mihomo binary not found: {args.mihomo}", file=sys.stderr)
        return 1
    try:
        sing_box = str(confine_path(sing_box, must_exist=True, executable=True))
        mihomo = str(confine_path(mihomo, must_exist=True, executable=True))
    except UnsafePathError as exc:
        print(f"invalid binary: {exc}", file=sys.stderr)
        return 1

    errors: list[str] = []
    for prefix in args.prefixes:
        errors.extend(validate_prefix(
            output_dir, prefix, str(sing_box), str(mihomo), home,
            expected_nodes=expected_by_prefix.get(prefix),
        ))

    if errors:
        print("\nFAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("all client validation checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
