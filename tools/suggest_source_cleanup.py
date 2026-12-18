#!/usr/bin/env python3
"""根据 output/stats.json 和 output/source_audit.json 生成订阅源清理建议。

默认只读；可输出 Markdown 报告、机器可读 JSON，以及禁用源的 YAML 预览。
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import yaml

from core.fetcher import OVERALL_TIMEOUT_ERROR
from core.stats import derived_source_identity, url_digest


def _load_json(path: Path, default: Any) -> Any:
    try:
        with path.open(encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def _md_table(headers: Iterable[str], rows: Iterable[Iterable[Any]]) -> list[str]:
    headers = [str(h) for h in headers]
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(str(c) for c in row) + " |")
    return lines


def _audit_by_name(source_audit: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """按来源标识索引审计行；无名行（name 缺失/空）用与 stats 相同的派生标识关联。"""
    rows = source_audit.get("sources", []) if isinstance(source_audit, dict) else []
    if not isinstance(rows, list):
        return {}
    indexed: dict[str, dict[str, Any]] = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        name = row.get("name")
        if name:
            indexed[str(name)] = row
            continue
        url = str(row.get("url") or "").strip()
        if url:
            indexed[derived_source_identity(url)] = row
    return indexed


def _audit_evidence_is_newer(audit_time: str, score_data: Mapping[str, Any], score_dead: int) -> bool:
    """审计观测是否晚于主流程最近一次决定性观测。

    旧 stats 没有 `last_observed_at` 时退回保守规则：只允许非 0 的主流程计数让位给审计证据，
    保留主流程成功（计数 0）的边界，避免旧审计失败链重新生成禁用建议。
    """
    observed_at = str(score_data.get("last_observed_at") or "").strip()
    if audit_time and observed_at:
        return audit_time > observed_at
    return score_dead > 0


def build_cleanup_suggestions(
    stats: dict[str, Any],
    source_audit: dict[str, Any],
    min_tested: int = 5,
    disable_dead_threshold: int = 2,
) -> dict[str, list[dict[str, Any]]]:
    scores = stats.get("source_scores", {}) if isinstance(stats, dict) else {}
    if not isinstance(scores, dict):
        scores = {}
    audit = _audit_by_name(source_audit)

    disable: list[dict[str, Any]] = []
    downweight: list[dict[str, Any]] = []
    prefer: list[dict[str, Any]] = []
    observe: list[dict[str, Any]] = []

    stats_time = str(stats.get("timestamp") or "").strip() if isinstance(stats, dict) else ""
    audit_time = (
        str(source_audit.get("generated_at_utc") or "").strip()
        if isinstance(source_audit, dict) else ""
    )
    # 审计报告比 stats.json 更新（如维护者只重跑了审计）：以最新审计观测为准
    both_times = bool(stats_time and audit_time)
    audit_is_newer = both_times and audit_time > stats_time
    # stats.json 不比审计旧：同名换过 URL 时，旧审计行不能覆盖新 URL 的统计
    stats_is_newer = both_times and stats_time >= audit_time

    names = set(scores) | set(audit)
    for name in sorted(names):
        score_data = scores.get(name, {}) if isinstance(scores.get(name, {}), dict) else {}
        audit_data = audit.get(name, {}) if isinstance(audit.get(name, {}), dict) else {}
        rec = str(score_data.get("recommendation") or "observe")
        tested = int(score_data.get("tested", 0) or 0)
        score = float(score_data.get("score", 0) or 0)
        pass_rate = score_data.get("pass_rate")
        parsed_nodes = score_data.get("parsed_nodes", audit_data.get("nodes", 0))
        score_dead = int(score_data.get("consecutive_dead") or 0)
        audit_dead = int(audit_data.get("consecutive_dead") or 0)
        audit_url = str(audit_data.get("url") or "")
        audit_timed_out = audit_data.get("error") == OVERALL_TIMEOUT_ERROR
        stats_digest = str(score_data.get("url_digest") or "")
        # 主流程 stats 的失败计数只属于生成它的那条 URL：审计行若是同名新 URL，旧观测不能沿用
        url_matches = not (
            stats_digest and audit_url and stats_digest != url_digest(audit_url)
        )
        if not url_matches and stats_is_newer:
            # stats 更新：审计行属于旧 URL，整行忽略，按当前 stats 证据与摘要绑定停用目标
            audit_data = {}
            audit_url = ""
            audit_dead = 0
            audit_timed_out = False
        timed_out = False
        if not url_matches and not stats_is_newer:
            # 审计更新或先后不明：旧 stats 不适用于当前 URL，只保留审计行自身证据
            tested = 0
            score = 0.0
            pass_rate = None
            parsed_nodes = int(audit_data.get("nodes", 0) or 0)
            consecutive_dead = audit_dead
            rec = "observe"
            timed_out = audit_timed_out
        elif audit_is_newer and audit_data and audit_timed_out:
            # 更新的是审计报告但本轮整体超时：采用审计保留的计数并只按超时观察，不回退到旧 stats
            consecutive_dead = audit_dead
            rec = "observe"
            timed_out = True
        elif audit_is_newer and audit_data and not audit_timed_out:
            # 更新的是审计报告：不让旧 stats 的失败计数停用审计已确认恢复的源
            consecutive_dead = audit_dead
            if rec == "disable-candidate":
                rec = "observe"
        else:
            if "consecutive_dead" in score_data:
                # 主流程每轮在审计之后运行，它的计数是更新的观测：成功（0）或本轮失败计数
                # 都会截断审计那条可能跨过主流程成功的失败链，取 max 会把成功前后的两段拼起来
                consecutive_dead = score_dead
            else:
                consecutive_dead = audit_dead
            if "last_fetch_error" in score_data:
                if score_data.get("last_fetch_error") == OVERALL_TIMEOUT_ERROR:
                    # 主流程本轮只是批次总超时：没有新证据。只有审计观测晚于主流程最近一次
                    # 决定性观测且非超时时，才采用它的真实失败证据；主流程成功后的 0 边界不能被旧审计覆盖
                    if (
                        audit_data
                        and not audit_timed_out
                        and "consecutive_dead" in audit_data
                        and _audit_evidence_is_newer(audit_time, score_data, score_dead)
                    ):
                        consecutive_dead = audit_dead
                        rec = "observe"
                    else:
                        timed_out = True
            else:
                # 旧 stats 没有抓取错误字段时退回审计行的 error；整体超时不是源自身失败证据
                timed_out = audit_timed_out
        row = {
            "name": name,
            "url": audit_url,
            "score": round(score, 3),
            "recommendation": rec,
            "tested": tested,
            "pass_rate": pass_rate,
            "parsed_nodes": parsed_nodes,
            "consecutive_dead": consecutive_dead,
            "reason": "",
        }
        if stats_digest:
            # 无审计行时用于核对当前配置 URL 并绑定停用目标
            row["url_digest"] = stats_digest
        if timed_out:
            row["reason"] = "本轮批次总超时（保留历史计数，不建议停用）"
            observe.append(row)
        elif consecutive_dead >= disable_dead_threshold or rec == "disable-candidate":
            row["reason"] = f"连续死亡次数 >= {disable_dead_threshold}"
            disable.append(row)
        elif rec == "downweight" or (tested >= min_tested and score < 0.25):
            row["reason"] = f"已测数量 >= {min_tested} 且评分偏低"
            downweight.append(row)
        elif rec == "prefer":
            row["reason"] = "源评分较高"
            prefer.append(row)
        else:
            row["reason"] = "证据不足或评分中性"
            observe.append(row)

    disable.sort(key=lambda r: (-int(r.get("consecutive_dead", 0)), float(r.get("score", 0))))
    downweight.sort(key=lambda r: (float(r.get("score", 0)), -int(r.get("tested", 0))))
    prefer.sort(key=lambda r: (-float(r.get("score", 0)), -int(r.get("tested", 0))))
    observe.sort(key=lambda r: (str(r.get("name", ""))))
    return {"disable": disable, "downweight": downweight, "prefer": prefer, "observe": observe}


def _format_rows(rows: list[dict[str, Any]]) -> list[list[Any]]:
    return [[
        r.get("name", "-"),
        r.get("score", "-"),
        r.get("tested", 0),
        r.get("pass_rate", "-"),
        r.get("parsed_nodes", 0),
        r.get("consecutive_dead", 0),
        r.get("reason", "-"),
        r.get("url", "-"),
    ] for r in rows]


def build_cleanup_payload(
    output_dir: str = "output",
    min_tested: int = 5,
    disable_dead_threshold: int = 2,
) -> dict[str, Any]:
    out = Path(output_dir)
    stats = _load_json(out / "stats.json", {})
    audit = _load_json(out / "source_audit.json", {})
    suggestions = build_cleanup_suggestions(stats, audit, min_tested, disable_dead_threshold)
    return {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "min_tested": min_tested,
        "disable_dead_threshold": disable_dead_threshold,
        "summary": {key: len(value) for key, value in suggestions.items()},
        "suggestions": suggestions,
    }


def build_cleanup_report(
    output_dir: str = "output",
    min_tested: int = 5,
    disable_dead_threshold: int = 2,
) -> str:
    payload = build_cleanup_payload(output_dir, min_tested, disable_dead_threshold)
    suggestions = payload["suggestions"]

    lines: list[str] = [
        "# 订阅源清理建议",
        "",
        f"生成时间：{payload['generated_at']}",
        "",
        "本报告默认只读。修改 `config/sources.yaml` 前请人工复核。",
        "",
        "## 摘要",
        "",
    ]
    lines.extend(_md_table(["分类", "数量"], [[k, len(v)] for k, v in suggestions.items()]))

    headers = ["订阅源", "评分", "已测", "通过率", "解析数", "连续死亡", "原因", "URL"]
    for title, key in [
        ("建议禁用", "disable"),
        ("建议降权", "downweight"),
        ("建议优先保留", "prefer"),
        ("继续观察", "observe"),
    ]:
        rows = suggestions[key]
        lines += ["", f"## {title}", ""]
        if rows:
            lines.extend(_md_table(headers, _format_rows(rows)))
        else:
            lines.append("无记录。")
    return "\n".join(lines) + "\n"


def filter_names(names: set[str], only: set[str] | None = None, exclude: set[str] | None = None) -> set[str]:
    """根据白名单/黑名单过滤待处理订阅源名称。"""
    filtered = set(names)
    if only:
        filtered &= set(only)
    if exclude:
        filtered -= set(exclude)
    return filtered


def _parse_name_set(value: str) -> set[str]:
    return {item.strip() for item in value.split(",") if item.strip()}


_DIGEST_BINDING_PREFIX = "digest:"


def _disable_target_value(row: Mapping[str, Any]) -> str:
    """优先用审计行 URL 绑定停用目标；没有审计行时用 stats 的 url_digest 绑定。"""
    url = str(row.get("url") or "")
    if url:
        return url
    digest = str(row.get("url_digest") or "")
    return f"{_DIGEST_BINDING_PREFIX}{digest}" if digest else ""


def select_disable_targets(
    rows: Iterable[Mapping[str, Any]],
    only: set[str] | None = None,
    exclude: set[str] | None = None,
) -> dict[str, str]:
    """按 --only/--exclude 过滤禁用建议，返回 {name: url 或 digest 绑定}，供写回时核对当前 URL。"""
    names = filter_names({str(r["name"]) for r in rows if r.get("name")}, only, exclude)
    return {
        str(r["name"]): _disable_target_value(r)
        for r in rows
        if r.get("name") and str(r["name"]) in names
    }


def _disable_sources_data(data: dict[str, Any], disable_targets: Mapping[str, str]) -> int:
    changed = 0
    for entry in data.get("sources", []):
        if not isinstance(entry, dict) or not entry.get("enabled", True):
            continue
        current_url = str(entry.get("url") or "")
        name = entry.get("name")
        if isinstance(name, str) and name:
            target_key = name
        elif name:
            continue
        elif current_url:
            # 无名源在 stats 里以派生标识聚合：建议与配置条目用同一派生键匹配
            target_key = derived_source_identity(current_url)
        else:
            continue
        if target_key not in disable_targets:
            continue
        expected_url = disable_targets[target_key]
        # 建议生成时绑定的 URL 必须与当前配置一致：同名条目若已换过 URL，旧建议不能落盘
        if not expected_url:
            continue
        if expected_url.startswith(_DIGEST_BINDING_PREFIX):
            expected_digest = expected_url[len(_DIGEST_BINDING_PREFIX):]
            if not expected_digest or url_digest(current_url) != expected_digest:
                continue
        elif current_url != expected_url:
            continue
        entry["enabled"] = False
        changed += 1
    return changed


def build_disable_patch_preview(sources_path: str, disable_targets: Mapping[str, str]) -> str:
    path = Path(sources_path)
    with path.open(encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    changed = _disable_sources_data(data, disable_targets)
    return yaml.dump({"changed": changed, "preview": data}, allow_unicode=True, sort_keys=False)


def apply_disable_suggestions(sources_path: str, disable_targets: Mapping[str, str]) -> int:
    """Apply disable suggestions with atomic write. Caller must perform confirmation checks."""
    if not disable_targets:
        return 0
    path = Path(sources_path)
    with path.open(encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    changed = _disable_sources_data(data, disable_targets)
    if changed:
        tmp = path.with_suffix(path.suffix + ".tmp")
        tmp.write_text(yaml.dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
        tmp.replace(path)
    return changed


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="output")
    parser.add_argument("--sources", default="config/sources.yaml")
    parser.add_argument("--output", default="output/source_cleanup_suggestions.md")
    parser.add_argument("--json-output", default="", help="可选：机器可读 JSON 输出路径")
    parser.add_argument("--patch-preview", default="", help="可选：禁用源 YAML 预览输出路径")
    parser.add_argument("--apply", action="store_true", help="将禁用建议应用到 sources.yaml；必须同时传 --confirm-disable")
    parser.add_argument("--confirm-disable", action="store_true", help="--apply 的安全确认开关")
    parser.add_argument("--only", default="", help="逗号分隔的允许处理源名称；为空表示允许全部禁用建议")
    parser.add_argument("--exclude", default="", help="逗号分隔的排除源名称")
    parser.add_argument("--min-tested", type=int, default=5)
    parser.add_argument("--disable-dead-threshold", type=int, default=2)
    args = parser.parse_args()

    if args.min_tested < 0:
        parser.error("--min-tested 必须 >= 0")
    if args.disable_dead_threshold < 1:
        parser.error("--disable-dead-threshold 必须 >= 1")
    if args.apply and not args.confirm_disable:
        parser.error("--apply 必须同时传 --confirm-disable")

    only_names = _parse_name_set(args.only)
    exclude_names = _parse_name_set(args.exclude)

    report = build_cleanup_report(args.output_dir, args.min_tested, args.disable_dead_threshold)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report, encoding="utf-8")
    print(f"订阅源清理建议已写入：{output}")

    if args.json_output:
        payload = build_cleanup_payload(args.output_dir, args.min_tested, args.disable_dead_threshold)
        json_path = Path(args.json_output)
        json_path.parent.mkdir(parents=True, exist_ok=True)
        json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"订阅源清理 JSON 已写入：{json_path}")

    if args.patch_preview:
        stats = _load_json(Path(args.output_dir) / "stats.json", {})
        audit = _load_json(Path(args.output_dir) / "source_audit.json", {})
        suggestions = build_cleanup_suggestions(stats, audit, args.min_tested, args.disable_dead_threshold)
        disable_targets = select_disable_targets(suggestions["disable"], only_names, exclude_names)
        preview = build_disable_patch_preview(args.sources, disable_targets)
        patch_path = Path(args.patch_preview)
        patch_path.parent.mkdir(parents=True, exist_ok=True)
        patch_path.write_text(preview, encoding="utf-8")
        print(f"禁用源预览已写入：{patch_path}")

    if args.apply:
        stats = _load_json(Path(args.output_dir) / "stats.json", {})
        audit = _load_json(Path(args.output_dir) / "source_audit.json", {})
        suggestions = build_cleanup_suggestions(stats, audit, args.min_tested, args.disable_dead_threshold)
        disable_targets = select_disable_targets(suggestions["disable"], only_names, exclude_names)
        changed = apply_disable_suggestions(args.sources, disable_targets)
        print(f"已应用禁用建议到 {args.sources}；变更数量={changed}")


if __name__ == "__main__":
    main()
