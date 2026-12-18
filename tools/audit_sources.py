"""
订阅源审计工具
- 测试每个源的存活性（HTTP 状态、节点数）
- 估算"最近更新时间"：通过比较两次抓取的节点 fingerprint 集合
- 标记动态 URL vs 静态 URL
- 输出建议禁用的源
"""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
import time
from pathlib import Path

# 让脚本能从仓库根运行
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import yaml

from core.fetcher import OVERALL_TIMEOUT_ERROR, fetch_all, load_sources
from core.path_safety import UnsafePathError, confine_child_file, confine_path
from core.stats import url_digest


def is_dynamic(url: str) -> bool:
    return "%" in url


def _history_key(row: dict[str, object]) -> str:
    url = str(row.get("url", "") or "").strip()
    if url:
        return url
    # 旧报告里缺 url 的行仍可读取，但 audit() 只按 url 查历史，
    # 避免旧 name 把死链计数带到一个已经换过 URL 的新源上。
    return str(row.get("name", "") or "").strip()


def load_previous_audit(path: str) -> dict[str, int]:
    """加载上次审计结果，返回 {url: consecutive_dead}，兼容旧 list 格式和新 payload 格式。"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            prev = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

    rows = prev.get("sources", []) if isinstance(prev, dict) else prev
    if not isinstance(rows, list):
        return {}
    history: dict[str, int] = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        key = _history_key(row)
        if not key:
            continue
        try:
            history[key] = int(row.get("consecutive_dead", 0) or 0)
        except (TypeError, ValueError):
            history[key] = 0
    return history




def _read_json_file(path: str) -> dict[str, object] | None:
    """读取 JSON 文件；与 stats 工具一致，先经 path_safety 收口，拒绝越界/符号链接逃逸。"""
    try:
        safe = confine_path(path, must_exist=True)
    except UnsafePathError:
        try:
            safe = confine_child_file(Path(path).parent, Path(path).name)
        except UnsafePathError:
            return None
    try:
        with safe.open("r", encoding="utf-8") as f:
            payload = json.load(f)
    except (OSError, json.JSONDecodeError):
        return None
    return payload if isinstance(payload, dict) else None


def load_previous_audit_time(path: str) -> str:
    """读取上一份审计报告的生成时间（UTC），供与主流程观测时间比较先后。"""
    prev = _read_json_file(path)
    if prev is None:
        return ""
    return str(prev.get("generated_at_utc") or "").strip()


def _main_override_eligible(data: dict[str, object], stats_time: str, prev_audit_time: str) -> bool:
    """主流程对该来源的最新决定性观测是否晚于上一份审计时间。"""
    observed_at = str(data.get("last_observed_at") or "").strip()
    if observed_at:
        return observed_at > prev_audit_time
    if not stats_time or stats_time <= prev_audit_time:
        return False
    return data.get("last_fetch_error") != OVERALL_TIMEOUT_ERROR


def load_main_dead_overrides(output: str, prev_audit_time: str) -> dict[str, int]:
    """读取上一份审计之后主流程对同一 URL 的最新决定性观测（URL 摘要 -> consecutive_dead）。

    - 新 stats 带 `last_observed_at`：仅当该时间晚于上一份审计时间时采用（成功为 0，失败为其累计计数）；
    - 旧 stats 无观测时间：退回比较 stats.timestamp，且排除批次总超时（无新证据）。
    """
    if not prev_audit_time:
        return {}
    stats = _read_json_file(str(Path(output).with_name("stats.json")))
    if stats is None:
        return {}
    scores = stats.get("source_scores")
    if not isinstance(scores, dict):
        return {}
    stats_time = str(stats.get("timestamp") or "").strip()
    overrides: dict[str, int] = {}
    for data in scores.values():
        if not isinstance(data, dict):
            continue
        digest = str(data.get("url_digest") or "").strip()
        if not digest or not _main_override_eligible(data, stats_time, prev_audit_time):
            continue
        try:
            overrides[digest] = int(data.get("consecutive_dead", 0) or 0)
        except (TypeError, ValueError):
            overrides[digest] = 0
    return overrides


def disable_dead_sources(sources_path: str, dead_urls: set[str]) -> int:
    """§2.4 原子写: 先写到 .tmp, 再 rename 替换原文件, 避免中途崩溃损坏 sources.yaml"""
    if not dead_urls:
        return 0
    path = Path(sources_path)
    with path.open(encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    changed = 0
    for entry in data.get("sources", []):
        if isinstance(entry, dict) and entry.get("url") in dead_urls and entry.get("enabled", True):
            entry["enabled"] = False
            changed += 1
    if changed:
        # 原子写: 写到 .tmp 再 rename, 避免 yaml.dump 中途崩溃损坏原文件
        tmp = path.with_suffix(path.suffix + ".tmp")
        tmp.write_text(yaml.dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
        tmp.replace(path)
    return changed

async def audit(sources_path: str, output: str, concurrency: int = 30, disable_dead_threshold: int = 0):
    sources = load_sources(sources_path)
    print(f"加载 {len(sources)} 个订阅源")
    print(f"  动态 URL: {sum(1 for s in sources if is_dynamic(s.url))}")
    print(f"  静态 URL: {sum(1 for s in sources if not is_dynamic(s.url))}")

    # 加载上次审计历史
    prev_dead = load_previous_audit(output)
    prev_audit_time = load_previous_audit_time(output)
    main_dead_overrides = load_main_dead_overrides(output, prev_audit_time)

    print("\n开始抓取...")
    start = time.time()
    results = await fetch_all(sources, concurrency=concurrency, timeout=15)
    elapsed = time.time() - start
    print(f"完成（{elapsed:.1f}s）")

    rows = []
    healthy, broken = 0, 0
    for r in results:
        is_dead = not r.success or len(r.nodes) == 0
        prev_count = prev_dead.get(r.source.url.strip(), 0)
        digest = url_digest(r.source.url)
        if digest in main_dead_overrides:
            # 上一份审计之后主流程对同一 URL 有更新的决定性观测（成功即 0）：以它为计数起点，
            # 避免把成功之前的旧审计失败链累加到成功之后
            prev_count = main_dead_overrides[digest]
        if r.error == OVERALL_TIMEOUT_ERROR:
            # 批次总超时不是源自身的失败证据：保留上次计数，不推进自动停用
            consecutive = prev_count
        else:
            consecutive = (prev_count + 1) if is_dead else 0

        row = {
            "url": r.source.url,
            "name": r.source.name,
            "dynamic": is_dynamic(r.source.url),
            "ok": r.success,
            "nodes": len(r.nodes),
            "bytes": r.bytes_received,
            "duration": round(r.duration, 2),
            "error": r.error,
            "consecutive_dead": consecutive,
        }
        rows.append(row)
        if r.success and len(r.nodes) > 0:
            healthy += 1
        else:
            broken += 1

    # 按节点数降序
    rows.sort(key=lambda x: -x["nodes"])

    # 文本报告
    lines = [
        "=" * 80,
        f"订阅源审计报告 - {time.strftime('%Y-%m-%d %H:%M:%S')}",
        "=" * 80,
        f"总数: {len(rows)} | 健康: {healthy} | 失效: {broken}",
        "",
        f"{'状态':<6}{'节点':<7}{'类型':<5}{'耗时':<7}{'连续死源':<8}URL",
        "-" * 80,
    ]
    for r in rows:
        status = "✅" if r["ok"] and r["nodes"] > 0 else ("⚠️ " if r["ok"] else "❌")
        kind = "动态" if r["dynamic"] else "静态"
        dead_str = f"{r['consecutive_dead']}次" if r["consecutive_dead"] > 0 else "-"
        lines.append(f"{status:<6}{r['nodes']:<7}{kind:<5}{r['duration']}s   {dead_str:<8}{r['url'][:60]}")
        if r["error"]:
            lines.append(f"        错误: {r['error']}")

    lines.append("")
    lines.append("建议禁用的源（无节点或抓取失败）:")
    for r in rows:
        if (not r["ok"] or r["nodes"] == 0) and r.get("error") != OVERALL_TIMEOUT_ERROR:
            lines.append(f"  - {r['url']}")
    timed_out = [r for r in rows if r.get("error") == OVERALL_TIMEOUT_ERROR]
    if timed_out:
        lines.append("")
        lines.append(f"本轮批次总超时未完成（不计入连续死源）: {len(timed_out)} 个")
        for r in timed_out:
            lines.append(f"  - {r['url']}")

    # 连续 2 次 0 节点的源（建议自动下线）；本轮批次总超时的源只是保留了历史计数，不算新失败证据
    auto_disable = [
        r for r in rows
        if r.get("error") != OVERALL_TIMEOUT_ERROR and r["consecutive_dead"] >= 2
    ]
    if auto_disable:
        lines.append("")
        lines.append("⚠️ 连续 2+ 次 0 节点的源（建议自动下线）:")
        for r in auto_disable:
            lines.append(f"  - [{r['consecutive_dead']}次] {r['name']}: {r['url']}")

    disabled_count = 0
    if disable_dead_threshold > 0:
        dead_urls = {
            r["url"] for r in rows
            if r.get("error") != OVERALL_TIMEOUT_ERROR and r["consecutive_dead"] >= disable_dead_threshold
        }
        disabled_count = disable_dead_sources(sources_path, dead_urls)
        lines.append("")
        lines.append(f"自动禁用阈值: {disable_dead_threshold} 次；本次禁用: {disabled_count} 个源")

    report = "\n".join(lines)
    print(report)

    # JSON 输出
    payload = {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        # UTC 时间供清理工具/主流程与 stats.json 的 timestamp 比较先后
        "generated_at_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
        "sources_total": len(rows),
        "healthy": healthy,
        "broken": broken,
        "auto_disable_candidates": auto_disable,
        "disabled_count": disabled_count,
        "sources": rows,
    }
    with open(output, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f"\nJSON 已保存到: {output}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sources", default="config/sources.yaml")
    parser.add_argument("--output", default="output/source_audit.json")
    parser.add_argument("--concurrency", type=int, default=30)
    parser.add_argument("--disable-dead-threshold", type=int, default=0,
                        help="连续死亡次数达到该阈值时自动将源 enabled=false；0 表示只报告不修改")
    args = parser.parse_args()
    
    # 参数验证
    if args.concurrency <= 0:
        parser.error("--concurrency must be positive")
    if args.disable_dead_threshold < 0:
        parser.error("--disable-dead-threshold must be >= 0")
    
    asyncio.run(audit(args.sources, args.output, args.concurrency, args.disable_dead_threshold))


if __name__ == "__main__":
    main()
