"""Statistics helpers for sampling, source quality, trend history, and node stability.

This module keeps reporting/health logic out of main.py so the pipeline entrypoint
can stay focused on orchestration.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from core.fetcher import OVERALL_TIMEOUT_ERROR
from core.path_safety import UnsafePathError, confine_child_file, confine_path


def url_digest(url: str) -> str:
    """来源 URL 的稳定摘要（用于跨轮核对来源身份，不暴露 URL 里可能含有的凭据）。"""
    return hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]


def derived_source_identity(url: str) -> str:
    """无名来源的派生标识。它与用户配置的名称共用 stats 键空间，配置校验必须拒绝同名冲突。"""
    return "url:" + url_digest(url)


def _read_output_json(output_dir: str, filename: str) -> dict[str, object]:
    """读取输出目录下的 JSON 报告；越界路径回退到该目录直接子文件，失败返回空 dict。"""
    try:
        path = confine_path(Path(output_dir) / filename, must_exist=True)
    except UnsafePathError:
        try:
            path = confine_child_file(output_dir, filename)
        except UnsafePathError:
            return {}
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def load_audit_success_digests(output_dir: str) -> set[str]:
    """读取比 stats.json 更新的本轮审计报告中确认成功的来源 URL 摘要。

    默认工作流先跑审计再跑主流程：审计成功应当打断主流程的连续失败计数，
    避免“上一轮主流程失败 → 本轮审计成功 → 本轮主流程失败”被拼成两次连续失败。
    仅在审计报告带 UTC 时间且确实晚于 stats.json 的 timestamp 时生效。
    """
    stats = _read_output_json(output_dir, "stats.json")
    audit = _read_output_json(output_dir, "source_audit.json")
    stats_time = str(stats.get("timestamp") or "").strip()
    audit_time = str(audit.get("generated_at_utc") or "").strip()
    if not stats_time or not audit_time or audit_time <= stats_time:
        return set()
    rows = audit.get("sources")
    if not isinstance(rows, list):
        return set()
    digests: set[str] = set()
    for row in rows:
        if not isinstance(row, dict) or row.get("ok") is not True:
            continue
        if str(row.get("error") or "") == OVERALL_TIMEOUT_ERROR:
            continue
        try:
            nodes = int(row.get("nodes", 0) or 0)
            dead = int(row.get("consecutive_dead", 0) or 0)
        except (TypeError, ValueError):
            continue
        url = str(row.get("url") or "").strip()
        if url and nodes > 0 and dead == 0:
            digests.add(url_digest(url))
    return digests


def smoothed_pass_rate(stats: dict[str, int]) -> float:
    passed = int(stats.get("pass", 0) or 0)
    failed = int(stats.get("fail", 0) or 0)
    return (passed + 1) / (passed + failed + 2)


def build_source_scores(
    source_nodes: dict[str, int],
    source_pass_rate: dict[str, dict[str, int]],
    source_dead_counts: dict[str, int] | None = None,
    source_digests: dict[str, str] | None = None,
    source_fetch_errors: dict[str, str] | None = None,
    source_observed_at: dict[str, str] | None = None,
) -> dict[str, dict[str, object]]:
    """Build stable source quality scores for reporting and weighted sampling.

    score roughly means: historical real-test quality, with small confidence bonus
    for sources that produced enough nodes and penalty for consecutive dead runs.

    source_digests 记录每个来源当前 URL 的摘要（跨轮继承失败计数前核对身份），
    source_fetch_errors 记录本轮抓取错误（批次总超时不算源自身失败证据）。
    source_observed_at 记录每个来源最近一次决定性主流程观测的 UTC 时间；批次总超时
    沿用上一份观测时间，供审计/清理工具判断证据先后。
    """
    source_dead_counts = source_dead_counts or {}
    names = set(source_nodes) | set(source_pass_rate) | set(source_dead_counts)
    scores: dict[str, dict[str, object]] = {}
    for name in sorted(names):
        counts = source_pass_rate.get(name, {})
        passed = int(counts.get("pass", 0) or 0)
        failed = int(counts.get("fail", 0) or 0)
        tested = passed + failed
        parsed = int(source_nodes.get(name, 0) or 0)
        consecutive_dead = int(source_dead_counts.get(name, 0) or 0)
        pass_rate = (passed / tested) if tested else None
        smoothed_rate = smoothed_pass_rate({"pass": passed, "fail": failed}) if tested else 0.5
        confidence = min(tested / 20, 1.0)
        parsed_bonus = min(parsed / 2000, 1.0) * 0.08
        dead_penalty = min(consecutive_dead * 0.15, 0.6)
        score = max(0.0, min(1.0, smoothed_rate * (0.35 + 0.65 * confidence) + parsed_bonus - dead_penalty))
        fetch_error = str((source_fetch_errors or {}).get(name, "") or "")
        if fetch_error == OVERALL_TIMEOUT_ERROR:
            # 批次总超时只是保留历史计数，不是新的源失败证据：不生成停用建议
            recommendation = "observe"
        elif consecutive_dead >= 2:
            recommendation = "disable-candidate"
        elif tested >= 5 and score < 0.25:
            recommendation = "downweight"
        elif tested >= 5 and score >= 0.7:
            recommendation = "prefer"
        else:
            recommendation = "observe"
        entry: dict[str, object] = {
            "score": round(score, 3),
            "pass_rate": round(pass_rate, 3) if pass_rate is not None else None,
            "smoothed_pass_rate": round(smoothed_rate, 3),
            "pass": passed,
            "fail": failed,
            "tested": tested,
            "parsed_nodes": parsed,
            "consecutive_dead": consecutive_dead,
            "recommendation": recommendation,
        }
        if source_digests is not None:
            entry["url_digest"] = source_digests.get(name, "")
        if source_fetch_errors is not None:
            entry["last_fetch_error"] = source_fetch_errors.get(name, "")
        if source_observed_at is not None:
            entry["last_observed_at"] = str(source_observed_at.get(name, "") or "")
        scores[name] = entry
    return scores


def load_historical_pass_rates(output_dir: str) -> tuple[dict[str, float], dict[str, float]]:
    stats_path = Path(output_dir) / "stats.json"
    if not stats_path.exists():
        return {}, {}
    try:
        stats = json.loads(stats_path.read_text(encoding="utf-8"))
    except Exception:
        return {}, {}
    protocol_rates = {
        name: smoothed_pass_rate(values)
        for name, values in (stats.get("protocol_pass_rate") or {}).items()
        if isinstance(values, dict)
    }
    source_scores = stats.get("source_scores") or {}
    source_rates = {
        name: float(values.get("score", 0.5))
        for name, values in source_scores.items()
        if isinstance(values, dict)
    }
    if not source_rates:
        source_rates = {
            name: smoothed_pass_rate(values)
            for name, values in (stats.get("source_pass_rate") or {}).items()
            if isinstance(values, dict)
        }
    return protocol_rates, source_rates


def _load_matching_source_scores(
    output_dir: str,
    current_digests: dict[str, str] | None = None,
) -> dict[str, dict[str, object]]:
    """读取上一份 stats.json 中与当前来源 URL 摘要一致的 source_scores 条目。"""
    stats = _read_output_json(output_dir, "stats.json")
    scores = stats.get("source_scores") if isinstance(stats, dict) else None
    if not isinstance(scores, dict):
        return {}
    matched: dict[str, dict[str, object]] = {}
    for name, data in scores.items():
        if not isinstance(data, dict):
            continue
        key = str(name)
        if current_digests is not None and key in current_digests:
            stored = data.get("url_digest")
            if not isinstance(stored, str) or stored != current_digests[key]:
                # 同名换过 URL 或旧历史没有身份信息：不能把另一条来源的失败计数带过来
                continue
        matched[key] = data
    return matched


def load_source_dead_counts(
    output_dir: str,
    current_digests: dict[str, str] | None = None,
) -> dict[str, int]:
    """读取上一轮 stats.json 中各来源的连续死亡次数，供本轮 +1 继承。

    传入 current_digests（来源身份 -> 当前 URL 摘要）时，仅继承 URL 身份与当前来源
    一致的历史计数：同名但已换 URL 的来源或缺少身份信息的旧历史都从头计数。
    """
    counts: dict[str, int] = {}
    for key, data in _load_matching_source_scores(output_dir, current_digests).items():
        value = data.get("consecutive_dead", 0)
        try:
            counts[key] = int(value) if isinstance(value, (int, float, str)) else 0
        except (TypeError, ValueError):
            counts[key] = 0
    return counts


def load_source_observed_at(
    output_dir: str,
    current_digests: dict[str, str] | None = None,
) -> dict[str, str]:
    """读取上一轮 stats.json 中各来源最近一次决定性主流程观测时间（UTC）。

    批次总超时保留的观测时间原样继承；同名换过 URL 的来源不继承。
    """
    observed: dict[str, str] = {}
    for key, data in _load_matching_source_scores(output_dir, current_digests).items():
        value = data.get("last_observed_at")
        if isinstance(value, str) and value.strip():
            observed[key] = value.strip()
    return observed


# ============================================================
# Node stability tracking (per-fingerprint pass/fail history)
# ============================================================

def load_node_stability(output_dir: str) -> dict[str, dict[str, object]]:
    """Load node stability history from node_stability.json.

    Returns a dict keyed by fingerprint:
        {fp: {"consecutive_pass": N, "consecutive_fail": N, "total_pass": N, "total_fail": N, "last_seen": "..."}}
    """
    path = Path(output_dir) / "node_stability.json"
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and "nodes" in data:
            return data["nodes"]
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def update_node_stability(
    output_dir: str,
    passed_fingerprints: list[str],
    failed_fingerprints: list[str],
    timestamp: str,
    keep_recent: int = 5000,
) -> dict[str, dict[str, object]]:
    """Update node stability history with this run's results.

    Tracks consecutive pass/fail and total pass/fail per fingerprint.
    Keeps only the most recent `keep_recent` fingerprints to bound file size.
    """
    path = Path(output_dir) / "node_stability.json"
    nodes: dict[str, dict[str, object]] = load_node_stability(str(Path(output_dir)))

    all_fps = set(passed_fingerprints) | set(failed_fingerprints)

    for fp in all_fps:
        entry = nodes.get(fp, {
            "consecutive_pass": 0,
            "consecutive_fail": 0,
            "total_pass": 0,
            "total_fail": 0,
            "last_seen": "",
        })
        entry = dict(entry)  # copy
        if fp in passed_fingerprints:
            entry["consecutive_pass"] = int(entry.get("consecutive_pass", 0)) + 1
            entry["consecutive_fail"] = 0
            entry["total_pass"] = int(entry.get("total_pass", 0)) + 1
        else:
            entry["consecutive_fail"] = int(entry.get("consecutive_fail", 0)) + 1
            entry["consecutive_pass"] = 0
            entry["total_fail"] = int(entry.get("total_fail", 0)) + 1
        entry["last_seen"] = timestamp
        nodes[fp] = entry

    # Prune: keep only fingerprints seen recently
    if len(nodes) > keep_recent:
        # Sort by last_seen descending, keep top N
        sorted_nodes = sorted(
            nodes.items(),
            key=lambda x: x[1].get("last_seen", ""),
            reverse=True,
        )
        nodes = dict(sorted_nodes[:keep_recent])

    payload = {
        "updated_at": timestamp,
        "total_tracked": len(nodes),
        "nodes": nodes,
    }
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return payload


def get_stable_nodes(stability: dict[str, dict[str, object]], min_consecutive: int = 3) -> list[str]:
    """Return fingerprints with >= min_consecutive consecutive passes."""
    return [
        fp for fp, data in stability.items()
        if isinstance(data, dict) and int(data.get("consecutive_pass", 0)) >= min_consecutive
    ]


def build_trend_entry(stats: dict[str, object]) -> dict[str, object]:
    return {
        "timestamp": stats.get("timestamp"),
        "duration_sec": stats.get("duration_sec"),
        "nodes_raw": stats.get("nodes_raw"),
        "nodes_dedup": stats.get("nodes_dedup"),
        "nodes_tcp_ok": stats.get("nodes_tcp_ok"),
        "nodes_real_ok": stats.get("nodes_real_ok"),
        "nodes_verified_output": stats.get("nodes_verified_output"),
        "nodes_global_output": stats.get("nodes_global_output"),
        "nodes_global_extra_from_cn_block": stats.get("nodes_global_extra_from_cn_block"),
        "real_test_errors": stats.get("real_test_errors", {}),
        "output_guard": stats.get("output_guard", {}),
    }


def build_trend_alerts(runs: list[dict[str, object]]) -> list[dict[str, object]]:
    alerts: list[dict[str, object]] = []
    if len(runs) < 2:
        return alerts

    latest = runs[-1]
    previous = runs[-2]

    latest_verified = int(latest.get("nodes_verified_output") or 0)
    previous_verified = int(previous.get("nodes_verified_output") or 0)
    if previous_verified > 0 and latest_verified < previous_verified * 0.5:
        alerts.append({
            "type": "verified_drop_50pct",
            "message": f"verified output dropped from {previous_verified} to {latest_verified}",
            "previous": previous_verified,
            "current": latest_verified,
        })

    latest_real = int(latest.get("nodes_real_ok") or 0)
    previous_real = int(previous.get("nodes_real_ok") or 0)
    if previous_real > 0 and latest_real < previous_real * 0.5:
        alerts.append({
            "type": "real_ok_drop_50pct",
            "message": f"real-test ok dropped from {previous_real} to {latest_real}",
            "previous": previous_real,
            "current": latest_real,
        })

    if len(runs) >= 4:
        last4 = runs[-4:]
        verified_values = [int(r.get("nodes_verified_output") or 0) for r in last4]
        if all(a > b for a, b in zip(verified_values, verified_values[1:])):
            alerts.append({
                "type": "verified_downtrend_4_runs",
                "message": "verified output decreased for 4 consecutive runs",
                "values": verified_values,
            })

    guard = latest.get("output_guard", {})
    if isinstance(guard, dict):
        preserved = [name for name, data in guard.items() if isinstance(data, dict) and data.get("preserved")]
        if preserved:
            alerts.append({
                "type": "output_guard_preserved",
                "message": "output shrink guard preserved previous files",
                "prefixes": preserved,
            })

    return alerts


def update_trend_history(output_dir: str, stats: dict[str, object], keep: int = 30) -> dict[str, object]:
    path = Path(output_dir) / "trend_history.json"
    runs: list[dict[str, object]] = []
    if path.exists():
        try:
            previous = json.loads(path.read_text(encoding="utf-8"))
            previous_runs = previous.get("runs", []) if isinstance(previous, dict) else previous
            if isinstance(previous_runs, list):
                runs = [r for r in previous_runs if isinstance(r, dict)]
        except Exception:
            runs = []
    runs.append(build_trend_entry(stats))
    if keep > 0:
        runs = runs[-keep:]
    trend_alerts = build_trend_alerts(runs)
    payload = {
        "updated_at": stats.get("timestamp"),
        "keep": keep,
        "runs": runs,
        "alerts": trend_alerts,
    }
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return payload
