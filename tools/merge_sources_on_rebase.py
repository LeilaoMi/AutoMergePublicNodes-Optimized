#!/usr/bin/env python3
"""rebase 撞上 `config/sources.yaml` 时，按「上游版本 + 本轮改了什么」合并，不整份覆盖上游。

`update.yml` 每轮的自动禁用写回（`tools/audit_sources.py`）会把整份配置重新 dump 一遍；
`discover-sources.yml` 同时在 `sources` 列表末尾追加新源。两者撞车时，旧写法
`git pull --rebase --strategy-option=theirs` 用本轮基于旧 commit 的整份配置解掉冲突，
上游刚追加的源被静默丢弃，退出码还是 0。

这里以条目 URL 身份为键，只搬 base→ours 的逐键差异到上游版本上，上游新增的源原样保留。
任一侧解析不了都退出非零，让工作流带着错误结束，而不是推一份不完整的配置。

路径按 `tools/check_active_sources.py` 的写法写死在仓库根：这个工具只在仓库根部运行，
CLI 传路径会把仓库写穿（SonarCloud 也把 CLI 路径当 path injection）。三份输入由
workflow 从 git 里取到 `.git/autonodes-sources/`（不进版本库、随 checkout 一起消失）：

    .git/autonodes-sources/sources.round-start.yaml   本轮起点 commit 上的配置
    .git/autonodes-sources/sources.round.yaml         本轮 audit 写出后的配置
    .git/autonodes-sources/sources.upstream.yaml      上游最新 commit 上的配置
"""
from __future__ import annotations

import argparse
import re
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any
from urllib.parse import unquote_plus

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.discovery import normalize_source_url, parse_sources_config, source_identity  # noqa: E402

EXIT_OK = 0
EXIT_MISMATCH = 1
EXIT_BAD_INPUT = 2

SOURCES_PATH = Path("config/sources.yaml")
SNAPSHOT_DIR = Path(".git/autonodes-sources")
ROUND_START_PATH = SNAPSHOT_DIR / "sources.round-start.yaml"
ROUND_PATH = SNAPSHOT_DIR / "sources.round.yaml"
UPSTREAM_PATH = SNAPSHOT_DIR / "sources.upstream.yaml"


class ConfigError(Exception):
    """某一侧配置不可用，无法据此合并。"""


def _yaml_error_summary(exc: yaml.YAMLError) -> str:
    """只报出错类型与位置：PyYAML 默认文本会附上出错行的源码片段。

    那一行可能正是维护者写的带账号密码或令牌的订阅链接，而这里的信息会直接进 Actions 日志
    （公开仓库日志公开可读）。行号列号足够定位问题，源码要不要给人看由维护者自己决定。
    """
    context = getattr(exc, "context", None)
    problem = getattr(exc, "problem", None) or exc.__class__.__name__
    mark = getattr(exc, "problem_mark", None)
    where = f"第 {mark.line + 1} 行第 {mark.column + 1} 列" if mark is not None else "位置未知"
    return f"{context}：{problem}（{where}）" if context else f"{problem}（{where}）"


def _identity(entry: Mapping[str, Any]) -> str | None:
    url = entry.get("url")
    if not isinstance(url, str) or not url.strip():
        return None
    # 与 validate_config 同一套身份：凭据与日期模板都要能把两条源分开，
    # 否则一条源的停用会被按键广播给配置契约认为是另一条的源
    return source_identity(url)


def _disabled(entry: Mapping[str, Any]) -> bool:
    return entry.get("enabled") is False


def load_config(path: Path, label: str) -> tuple[dict[str, Any], list[Mapping[str, Any]]]:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ConfigError(f"{label}（{path}）读不到：{exc}") from exc
    try:
        payload = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        raise ConfigError(f"{label}（{path}）不是合法 YAML：{_yaml_error_summary(exc)}") from exc
    parsed, entries = parse_sources_config(text)
    if not parsed or not isinstance(payload, dict):
        raise ConfigError(f"{label}（{path}）没有可用的 sources 列表")
    return payload, entries


def _index(entries: Sequence[Mapping[str, Any]]) -> dict[str, Mapping[str, Any]]:
    indexed: dict[str, Mapping[str, Any]] = {}
    for entry in entries:
        ident = _identity(entry)
        if ident is not None:
            indexed[ident] = entry
    return indexed


_MISSING = object()


def _touches_enabled(changed: Mapping[str, Any], dropped: set[str]) -> bool:
    return "enabled" in changed or "enabled" in dropped


def _audit_config(entry: Mapping[str, Any]) -> tuple[str, tuple[str, ...]]:
    """影响死源审计结论的条目配置：抓取方式与协议过滤。

    旧审计的 enabled: false 是基于本轮起点的这套配置测出来的，上游改了其中任一项，
    旧结论就不能直接套到新目标上（例如 ignore_protocols 变更会让有节点的源变成 0 节点）。
    协议过滤按集合比较，书写顺序不同不算变化。
    """
    kind = str(entry.get("kind") or "url")
    raw_ignore = entry.get("ignore_protocols") or []
    ignore = (
        tuple(sorted(str(proto) for proto in raw_ignore))
        if isinstance(raw_ignore, list)
        else (str(raw_ignore),)
    )
    return kind, ignore


def _entry_diff(base_entry: Mapping[str, Any], our_entry: Mapping[str, Any]) -> tuple[dict[str, Any], set[str]]:
    """本轮对同一条目改了哪些键，以及删掉了哪些键。"""
    changed = {key: value for key, value in our_entry.items() if base_entry.get(key, _MISSING) != value}
    dropped = {key for key in base_entry if key not in our_entry}
    return changed, dropped


def build_merged(
    theirs_doc: Mapping[str, Any],
    theirs_entries: Sequence[Mapping[str, Any]],
    base_entries: Sequence[Mapping[str, Any]],
    our_entries: Sequence[Mapping[str, Any]],
) -> tuple[dict[str, Any], dict[str, Any]]:
    """把 base→ours 的改动套到上游版本上，返回 (合并后的文档, 统计)。"""
    base_index = _index(base_entries)
    our_index = _index(our_entries)
    removed = set(base_index) - set(our_index)
    changes: dict[str, tuple[dict[str, Any], set[str]]] = {}
    for ident, our_entry in our_index.items():
        base_entry = base_index.get(ident)
        if base_entry is None:
            continue
        changed, dropped = _entry_diff(base_entry, our_entry)
        if changed or dropped:
            changes[ident] = (changed, dropped)
    additions = [entry for ident, entry in our_index.items() if ident not in base_index]

    merged: list[dict[str, Any]] = []
    kept: set[str] = set()
    upstream_added: list[str] = []
    withheld: list[str] = []
    for entry in theirs_entries:
        ident = _identity(entry)
        if ident is not None:
            if ident in removed:
                continue
            kept.add(ident)
            if ident not in base_index:
                upstream_added.append(ident)
        merged_entry = dict(entry)
        if ident is not None and ident in changes:
            changed, dropped = changes[ident]
            base_entry = base_index[ident]
            if _touches_enabled(changed, dropped) and _audit_config(base_entry) != _audit_config(entry):
                # 上游改了影响审计结果的配置（抓取方式或 ignore_protocols）：本轮那条 enabled: false
                # 是对旧配置测出来的，套到新配置上会让源被跳过、下一轮审计也不会重新测它。
                # 留上游的结论，等下一轮重新判定。
                changed = {key: value for key, value in changed.items() if key != "enabled"}
                dropped = dropped - {"enabled"}
                withheld.append(ident)
            merged_entry.update(changed)
            for key in dropped:
                merged_entry.pop(key, None)
        merged.append(merged_entry)
    appended = 0
    for entry in additions:
        ident = _identity(entry)
        if ident is not None and ident in kept:
            continue
        merged.append(dict(entry))
        appended += 1
        if ident is not None:
            kept.add(ident)

    lost = (set(_index(theirs_entries)) - removed) - kept
    if lost:
        raise ConfigError("合并结果会丢掉上游条目：" + "、".join(_label(ident) for ident in sorted(lost)))

    document = dict(theirs_doc)
    document["sources"] = merged
    stats = {
        "upstream": len(theirs_entries),
        "applied": len(changes),
        "removed": len(removed),
        "additions": appended,
        "upstream_added": upstream_added,
        "withheld": withheld,
    }
    return document, stats


def dump_config(document: Mapping[str, Any]) -> str:
    """与 `audit_sources.disable_dead_sources` 同一套 dump 参数，写回后风格一致。"""
    return yaml.dump(dict(document), allow_unicode=True, sort_keys=False)


_SENSITIVE_QUERY_KEYWORDS = frozenset(
    {"token", "key", "apikey", "secret", "sig", "signature", "auth", "password", "passwd", "pwd", "credential"}
)


_URL_SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.\-]*://")


def _redact_userinfo(url: str) -> str:
    """URL 的 authority 里带 userinfo 就换成 `***`；路径与查询串里的 `@` 不动。"""
    scheme = _URL_SCHEME.match(url)
    if scheme is None:
        return url
    rest = url[scheme.end() :]
    cut = len(rest)
    for delimiter in "/?#":
        index = rest.find(delimiter)
        if index != -1:
            cut = min(cut, index)
    authority, tail = rest[:cut], rest[cut:]
    _, at, host = authority.rpartition("@")
    if not at:
        return url
    return f"{url[: scheme.end()]}***@{host}{tail}"


def _redact_bare_userinfo(identity: str) -> str:
    """不是 URL 的身份里也可能带 `账号:密码@` 前缀（配置本身不合法，但已进过日志）。"""
    head, at, rest = identity.partition("@")
    if at and ":" in head and "/" not in head:
        return f"***@{rest}"
    return identity


def _label(identity: str) -> str:
    """诊断输出用的来源标签：身份键要能区分凭据，日志里不能把它打出来。

    `source_identity` 为了让两条凭据不同的源不合并，把 userinfo 保留在键里；键还带着查询串。
    但这里的输出会进 Actions 日志（公开仓库日志公开可读），维护者加一条带账号密码或令牌的
    链接就会泄露，哪怕本轮没抓它、哪怕随后拒绝推送。身份照旧用于分条与比较，打印一律脱敏。

    身份有两种形态，都要脱敏：普通源是 `userinfo@归一化URL` 前缀式（`@` 左边是凭据）；
    含 `%` 的源（日期模板、编码路径）直接是原串 URL，凭据在 URL 的 authority 里。
    """
    scheme = _URL_SCHEME.search(identity)
    if scheme is None:
        text = _redact_bare_userinfo(identity)
    elif scheme.start() == 0:
        text = _redact_userinfo(identity)
    elif identity[: scheme.start()].endswith("@"):
        text = f"***@{_redact_userinfo(identity[scheme.start() :])}"
    else:
        text = identity
    base, marker, query = text.partition("?")
    if not marker:
        return text
    pairs = []
    for pair in query.split("&"):
        name, eq, value = pair.partition("=")
        # 参数名先按查询串规则解码再匹配敏感词，`?to%6Ben=...` 这类编码写法同样遮值。
        words = re.split(r"[_.-]", unquote_plus(name).lower())
        if eq and value and any(word in _SENSITIVE_QUERY_KEYWORDS for word in words):
            pairs.append(f"{name}=***")
        else:
            pairs.append(pair)
    return f"{base}?{'&'.join(pairs)}"


def describe(stats: Mapping[str, Any]) -> str:
    lines = [
        f"上游条目 {stats['upstream']} 条，本轮改动 {stats['applied']} 条，本轮删除 {stats['removed']} 条，本轮新增 {stats['additions']} 条",
    ]
    added = stats["upstream_added"]
    if added:
        lines.append(f"上游本轮新增的 {len(added)} 个源已保留：")
        lines.extend(f"  + {_label(url)}" for url in added)
    withheld = stats.get("withheld") or []
    if withheld:
        lines.append(f"上游改了影响审计结果的配置，本轮停用未套用（留下一轮审计重判）：{len(withheld)} 条")
        lines.extend(f"  - {_label(url)}" for url in withheld)
    return "\n".join(lines)


def _same_url_text(actual_url: Any, expected_url: Any) -> bool:
    """两个 URL 写法是不是同一个端点：等价写法（`:443`、主机大小写）不算差异。

    含日期模板时按原串比：`%Y` 与 `%y` 展开成不同的主机，不能归成一个。
    """
    if not isinstance(actual_url, str) or not isinstance(expected_url, str):
        return actual_url == expected_url
    if "%" in actual_url or "%" in expected_url:
        return actual_url.strip() == expected_url.strip()
    return normalize_source_url(actual_url.strip()) == normalize_source_url(expected_url.strip())


def _field_differences(actual: Mapping[str, Any], expected: Mapping[str, Any]) -> list[str]:
    """同一 URL 下哪些键对不上，包含被删掉的键。`enabled` 缺省为 True，按语义比较。"""
    differences: list[str] = []
    for key in sorted(set(actual) | set(expected)):
        if key == "enabled":
            if _disabled(actual) != _disabled(expected):
                differences.append(key)
            continue
        if key == "url" and key in actual and key in expected:
            if not _same_url_text(actual[key], expected[key]):
                differences.append(key)
            continue
        if actual.get(key, _MISSING) != expected.get(key, _MISSING):
            differences.append(key)
    return differences


def _compare(merged: Mapping[str, Any]) -> tuple[list[str], dict[str, list[str]], list[str]]:
    """比较磁盘上的配置与合并结果，返回 (缺失的源, 逐键不一致, 多出的源)。"""
    _, actual_entries = load_config(SOURCES_PATH, "rebase 后的 config/sources.yaml")
    actual_index = _index(actual_entries)
    merged_index = _index(merged["sources"])
    missing = sorted(set(merged_index) - set(actual_index))
    extra = sorted(set(actual_index) - set(merged_index))
    changed = {
        url: differences
        for url in sorted(set(actual_index) & set(merged_index))
        if (differences := _field_differences(actual_index[url], merged_index[url]))
    }
    return missing, changed, extra


def write_config(merged: Mapping[str, Any]) -> None:
    """原子写：先写 .tmp 再改名，中途崩溃不会留下半份 config/sources.yaml。"""
    tmp = SOURCES_PATH.with_suffix(SOURCES_PATH.suffix + ".tmp")
    tmp.write_text(dump_config(merged), encoding="utf-8")
    tmp.replace(SOURCES_PATH)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="按「上游版本 + 本轮改动」合并 config/sources.yaml")
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--write", action="store_true", help=f"把合并结果写到 {SOURCES_PATH}")
    target.add_argument("--check", action="store_true", help=f"只校验 {SOURCES_PATH} 与合并结果一致")
    args = parser.parse_args(argv)

    try:
        _, base_entries = load_config(ROUND_START_PATH, "本轮起点配置")
        _, our_entries = load_config(ROUND_PATH, "本轮写出配置")
        theirs_doc, theirs_entries = load_config(UPSTREAM_PATH, "上游配置")
        merged, stats = build_merged(theirs_doc, theirs_entries, base_entries, our_entries)
    except ConfigError as exc:
        print(f"::error::{exc}")
        return EXIT_BAD_INPUT

    print(describe(stats))

    if args.check:
        try:
            missing, changed, extra = _compare(merged)
        except ConfigError as exc:
            print(f"::error::{exc}")
            return EXIT_BAD_INPUT
        if extra:
            for url in extra:
                print(f"::error::{SOURCES_PATH} 里有合并结果之外的源：{_label(url)}")
        if missing or changed or extra:
            for url in missing:
                print(f"::error::rebase 后少了上游的源：{_label(url)}")
            for url, differences in changed.items():
                print(f"::error::rebase 后 {_label(url)} 的字段与本轮改动不一致：{', '.join(differences)}")
            return EXIT_MISMATCH
        print(f"{SOURCES_PATH} 与「上游 + 本轮改动」一致")
        return EXIT_OK

    write_config(merged)
    print(f"已写出 {SOURCES_PATH}")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
