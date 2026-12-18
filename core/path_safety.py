"""命令行路径收口：命令行/自动化代填的路径先限定在固定基准目录内再读写。

这些脚本在仓库根或 CI 临时目录运行，路径参数只应指向工作目录或系统临时目录
（含 GitHub Actions 的 RUNNER_TEMP）。`..`、绝对路径与符号链接先按真实路径规范化
再比较，逃不出基准目录；产物前缀只允许单个文件名片段，不能带路径分隔符。
"""
from __future__ import annotations

import os
import tempfile
from pathlib import Path

_SYSTEM_BIN_ROOTS = ("/usr/bin", "/usr/local/bin", "/bin")
_PREFIX_CHARS = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-")


class UnsafePathError(Exception):
    """命令行路径不在允许的基准目录内，或不是期望类型的文件。"""


def _allowed_roots(*, executable: bool) -> tuple[Path, ...]:
    roots = [Path.cwd(), Path(tempfile.gettempdir())]
    runner_temp = os.environ.get("RUNNER_TEMP")
    if runner_temp:
        roots.append(Path(runner_temp))
    if executable:
        roots.extend(Path(path) for path in _SYSTEM_BIN_ROOTS)
    return tuple(Path(os.path.realpath(root)) for root in roots)


def confine_path(raw: str | Path, *, must_exist: bool = False, executable: bool = False) -> Path:
    """把命令行路径解析成允许目录内的真实绝对路径。

    - `..`、相对路径与符号链接都经 `os.path.realpath` 规范化后再比较；
    - `executable=True` 时要求是带执行权限的普通文件，供 subprocess 使用；
    - 不合规抛 UnsafePathError，由调用方转成明确的错误信息与非零退出。
    """
    text = str(raw)
    resolved = Path(os.path.realpath(text))
    if not any(resolved == root or resolved.is_relative_to(root) for root in _allowed_roots(executable=executable)):
        raise UnsafePathError(f"路径不在允许的目录内（工作目录、临时目录）：{text}")
    if must_exist and not resolved.exists():
        raise UnsafePathError(f"路径不存在：{text}")
    if executable and not (resolved.is_file() and os.access(resolved, os.X_OK)):
        raise UnsafePathError(f"不是可执行文件：{text}")
    return resolved


def confine_child_file(base_dir: str | Path, filename: str) -> Path:
    """返回 base_dir 下固定文件名的真实路径，允许 base_dir 在工作目录/临时目录之外。

    供 `--output-dir` 这类 CLI 已接受、可指向任意可写目录的输出目录使用：文件名必须是
    不含路径分隔符的简单文件名，规范化后必须仍是 base_dir 的直接子文件，拒绝 `..`
    与符号链接逃逸。
    """
    name = str(filename)
    if (
        not name
        or name in (".", "..")
        or "/" in name
        or "\\" in name
        or "\x00" in name
        or Path(name).name != name
    ):
        raise UnsafePathError(f"非法的文件名：{filename!r}")
    base_text = str(base_dir)
    if "\x00" in base_text:
        raise UnsafePathError("路径包含空字符")
    base = Path(os.path.realpath(base_text))
    candidate = Path(os.path.realpath(base / name))
    if candidate.parent != base:
        raise UnsafePathError(f"路径不在输出目录内：{base_text}/{name}")
    return candidate


def confine_prefix(prefix: str) -> str:
    """产物前缀只允许简单的文件名片段，不能带路径分隔符或 `..`。"""
    if not prefix or not all(char in _PREFIX_CHARS for char in prefix):
        raise UnsafePathError(f"非法的产物前缀：{prefix!r}")
    return prefix
