#!/usr/bin/env python3
"""每周自动发现新订阅源，验真后追加到 config/sources.yaml。

链路：
    GitHub 搜索候选仓库 → 仓库信誉门槛 → 文件树/README 取白名单直链
    → 试抓解析 → 对照现有池子算净新增 → 抽样真测连通率
    → 写入 sources.yaml 并留发现日志

默认只读（dry run）：打印每个候选的判定原因，不碰任何文件；只有显式传 ``--apply``
且候选全部通过时才会写 ``sources.yaml`` 与发现日志，写入前必须过 ``validate_config``。
"""
from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
import tempfile
import time
from collections import Counter
from collections.abc import Awaitable, Callable, Mapping, Sequence
from dataclasses import asdict, dataclass
from datetime import UTC, date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.discovery import (
    AcceptedSource,
    DiscoveryError,
    DiscoveryPolicy,
    GitHubClient,
    RepoInfo,
    append_discovery_log,
    append_source_entries,
    assess_nodes,
    build_raw_url,
    build_source_entry,
    build_source_name,
    capacity_remaining,
    connectivity_rejection,
    count_active_sources,
    disabled_source_urls,
    dump_discovery_log,
    extract_source_urls,
    extract_whitelisted_urls,
    historical_removed_urls,
    load_discovery_log,
    load_sources_entries,
    normalize_source_url,
    repo_rejection_reason,
    select_candidate_paths,
    select_sample,
    unique_source_name,
    url_rejection_reason,
)
from core.fetcher import fetch_text_validated
from core.parser import Node, parse_content
from core.tester import SingBoxTester
from tools.validate_config import validate_sources

CST = timezone(timedelta(hours=8))

# 每周只查 3 组关键词；每组按最近更新排序取少量结果，控制 Search API 用量
SEARCH_QUERIES = (
    "v2ray subscription in:name,description fork:false archived:false",
    "clash subscription in:name,description fork:false archived:false",
    "free nodes subscription in:name,description fork:false archived:false",
)

DEFAULT_POOL_PATHS = ("output/all.urls", "output/global.urls")


@dataclass(frozen=True)
class Candidate:
    url: str
    repo: str
    path: str
    origin: str  # tree | readme


@dataclass
class Evaluation:
    candidate: Candidate
    reason: str | None = None
    parsed: int = 0
    new_nodes: int = 0
    sample_size: int = 0
    sample_passed: int = 0
    duration: float = 0.0

    def as_record(self) -> dict[str, Any]:
        return {
            "url": self.candidate.url,
            "repo": self.candidate.repo,
            "origin": self.candidate.origin,
            "reason": self.reason,
            "parsed": self.parsed,
            "new_nodes": self.new_nodes,
            "sample": self.sample_size,
            "passed": self.sample_passed,
        }


@dataclass(frozen=True)
class DiscoveryDeps:
    """外部依赖：单测里换成假 client / 假抓取 / 假测试器。"""

    client: GitHubClient
    fetch_text: Callable[[str, int], Awaitable[tuple[bool, str, int]]]
    test_nodes: Callable[[Sequence[Node]], Awaitable[Sequence[bool]]]


# ============================================================
# 上下文准备
# ============================================================

@dataclass
class DiscoveryContext:
    config_path: Path
    config_text: str
    entries: list[Mapping[str, Any]]
    active_sources: int
    blocked_urls: set[str]
    current_urls: set[str]
    disabled_urls: set[str]
    historical_removed: set[str]
    pool_fingerprints: set[str]
    pool_paths: list[str]


def load_pool_fingerprints(paths: Sequence[Path]) -> set[str]:
    fingerprints: set[str] = set()
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        fingerprints.update(node.fingerprint() for node in parse_content(text))
    return fingerprints


def resolve_pool_paths(explicit: Sequence[str]) -> list[Path]:
    if explicit:
        return [Path(item) for item in explicit]
    return [Path(item) for item in DEFAULT_POOL_PATHS if Path(item).is_file()]


def prepare_context(args: argparse.Namespace, client: GitHubClient) -> DiscoveryContext:
    config_path = Path(args.sources)
    try:
        config_text = config_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise DiscoveryError(f"读取 {config_path} 失败：{exc}") from exc
    entries = load_sources_entries(config_text)
    if not entries:
        raise DiscoveryError(f"{config_path} 里没有可解析的 sources 列表")
    current_urls = extract_source_urls(config_text)
    disabled_urls = disabled_source_urls(config_text)
    history_texts: list[str] = []
    for sha in client.list_file_commits(args.repo, args.repo_config_path, args.history_commits):
        text = client.file_text(args.repo, args.repo_config_path, sha)
        if text:
            history_texts.append(text)
    removed_urls = historical_removed_urls(history_texts, config_text)
    pool_paths = resolve_pool_paths(args.pool_urls)
    pool_fingerprints = load_pool_fingerprints(pool_paths)
    if not pool_fingerprints:
        checked = ", ".join(str(path) for path in pool_paths) or "（未指定也未找到默认路径）"
        raise DiscoveryError(f"没有可用的池子快照，净新增门槛无法判定：{checked}")
    if not any(path.name == "all.urls" for path in pool_paths):
        print(
            "[discovery] 警告：没拿到线上全量池 output/all.urls，"
            f"净新增门槛改用较小的快照（{' + '.join(str(path) for path in pool_paths)}）"
        )
    return DiscoveryContext(
        config_path=config_path,
        config_text=config_text,
        entries=entries,
        active_sources=count_active_sources(entries),
        blocked_urls=current_urls | disabled_urls | removed_urls,
        current_urls=current_urls,
        disabled_urls=disabled_urls,
        historical_removed=removed_urls,
        pool_fingerprints=pool_fingerprints,
        pool_paths=[str(path) for path in pool_paths],
    )


# ============================================================
# 候选收集
# ============================================================

def _url_leaf(url: str) -> str:
    try:
        return urlsplit(url).path.rsplit("/", 1)[-1] or "sub"
    except ValueError:
        return "sub"


def _url_owner(url: str) -> str:
    """README 里指向别家仓库的直链，按被指向仓库的 owner 命名，避免名字误导。"""
    try:
        parts = [segment for segment in urlsplit(url).path.split("/") if segment]
    except ValueError:
        return ""
    if parts and parts[0] == "gh" and len(parts) > 1:  # jsDelivr: /gh/<owner>/<repo>@<ref>/...
        parts = parts[1:]
    return parts[0] if parts else ""


def _repo_candidates(
    client: GitHubClient,
    repo: RepoInfo,
    policy: DiscoveryPolicy,
    seen: set[str],
    stats: Counter[str],
) -> list[Candidate]:
    """先看文件树里的订阅文件；一个都没有时退到 README 里的直链。"""
    paths = select_candidate_paths(client.list_tree(repo.full_name, repo.default_branch), max_paths=policy.max_files_per_repo)
    candidates: list[Candidate] = []
    if paths:
        for path in paths:
            url = build_raw_url(repo.full_name, repo.default_branch, path)
            key = normalize_source_url(url)
            if key in seen:
                stats["known-url"] += 1
                continue
            seen.add(key)
            candidates.append(Candidate(url=url, repo=repo.full_name, path=path, origin="tree"))
        return candidates

    readme = client.file_text(repo.full_name, "README.md", repo.default_branch)
    if not readme:
        return candidates
    for url in extract_whitelisted_urls(readme, policy.max_files_per_repo):
        key = normalize_source_url(url)
        if key in seen:
            stats["known-url"] += 1
            continue
        seen.add(key)
        owner = _url_owner(url) or repo.full_name.split("/")[0]
        candidates.append(Candidate(url=url, repo=f"{owner}/readme", path=_url_leaf(url), origin="readme"))
    return candidates


def collect_candidates(
    client: GitHubClient,
    policy: DiscoveryPolicy,
    now: datetime,
    blocked_urls: set[str],
) -> tuple[list[Candidate], Counter[str]]:
    stats: Counter[str] = Counter()
    candidates: list[Candidate] = []
    seen = set(blocked_urls)
    since = (now - timedelta(days=policy.max_repo_idle_days)).date().isoformat()
    for query in SEARCH_QUERIES:
        if len(candidates) >= policy.max_candidates:
            break
        for repo in client.search_repositories(f"{query} pushed:>={since}", per_page=policy.search_per_page):
            if len(candidates) >= policy.max_candidates:
                break
            stats["repos_seen"] += 1
            reason = repo_rejection_reason(repo, now, policy)
            if reason:
                stats[reason.split(":")[0]] += 1
                continue
            stats["repos_eligible"] += 1
            for candidate in _repo_candidates(client, repo, policy, seen, stats):
                if len(candidates) >= policy.max_candidates:
                    break
                candidates.append(candidate)
    return candidates, stats


# ============================================================
# 单个候选的判定
# ============================================================

async def evaluate_candidate(
    candidate: Candidate,
    deps: DiscoveryDeps,
    pool_fingerprints: set[str],
    policy: DiscoveryPolicy,
    fetch_timeout: int,
) -> Evaluation:
    started = time.monotonic()
    evaluation = Evaluation(candidate=candidate)
    reason = url_rejection_reason(candidate.url)
    if reason:
        evaluation.reason = reason
        return evaluation

    ok, text, _ = await deps.fetch_text(candidate.url, fetch_timeout)
    if not ok:
        evaluation.reason = f"fetch-failed:{text}"[:200]
        evaluation.duration = time.monotonic() - started
        return evaluation

    reason, assessment = assess_nodes(text, pool_fingerprints, policy)
    evaluation.parsed = assessment.parsed
    evaluation.new_nodes = assessment.new_nodes
    if reason:
        evaluation.reason = reason
        evaluation.duration = time.monotonic() - started
        return evaluation

    sample = select_sample(assessment.unique_nodes, policy.sample_size)
    flags = await deps.test_nodes(sample)
    evaluation.sample_size = len(sample)
    evaluation.sample_passed = sum(1 for flag in list(flags)[: len(sample)] if flag)
    evaluation.reason = connectivity_rejection(evaluation.sample_passed, len(sample), policy)
    evaluation.duration = time.monotonic() - started
    return evaluation


# ============================================================
# 写入
# ============================================================

def _comparable(value: Any) -> str:
    """YAML 会把 `discovered: 2026-12-21` 读回成 date，比较时按 ISO 文本拉平。"""
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    return str(value)


def _verify_appended(config_text: str, entries: Sequence[Mapping[str, Any]]) -> None:
    parsed = load_sources_entries(config_text)
    if len(parsed) < len(entries) or not entries:
        raise DiscoveryError("追加后的配置里找不到新增条目")
    for expected, actual in zip(parsed[-len(entries):], entries, strict=True):
        rendered = {key: actual.get(key) for key in ("url", "name", "kind", "discovered")}
        if {key: _comparable(value) for key, value in rendered.items()} != {
            key: _comparable(value) for key, value in expected.items()
        }:
            raise DiscoveryError(f"追加条目与预期不一致：{expected}")


def validate_candidate_config(config_path: Path, config_text: str) -> None:
    """写盘前把新配置落到临时文件过一遍 validate_config。"""
    handle = tempfile.NamedTemporaryFile(
        "w", dir=config_path.parent, prefix=".sources-", suffix=".yaml", delete=False, encoding="utf-8"
    )
    temp_path = Path(handle.name)
    try:
        with handle:
            handle.write(config_text)
        errors = validate_sources(str(temp_path))
    finally:
        temp_path.unlink(missing_ok=True)
    if errors:
        raise DiscoveryError("新配置未通过 validate_config：" + "；".join(errors[:5]))


def atomic_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(text, encoding="utf-8")
    temp.replace(path)


def write_discovery_log(path: Path, record: Mapping[str, Any]) -> None:
    records = append_discovery_log(load_discovery_log(path), record)
    atomic_write(path, dump_discovery_log(records))


# ============================================================
# 主流程
# ============================================================

def build_log_record(
    *,
    today: date,
    accepted: Sequence[AcceptedSource],
    evaluations: Sequence[Evaluation],
    context: DiscoveryContext,
    stats: Counter[str],
    dry_run: bool,
    duration: float,
) -> dict[str, Any]:
    return {
        "discovered": today.isoformat(),
        "generated_at": datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S"),
        "dry_run": dry_run,
        "active_sources_before": context.active_sources,
        "active_sources_after": context.active_sources + (0 if dry_run else len(accepted)),
        "current_sources": len(context.current_urls),
        "disabled_sources": len(context.disabled_urls),
        "historical_removed_urls": len(context.historical_removed),
        "pool_nodes": len(context.pool_fingerprints),
        "repos_seen": stats.get("repos_seen", 0),
        "repos_eligible": stats.get("repos_eligible", 0),
        "accepted": [
            {
                "url": source.url,
                "name": source.name,
                "parsed_nodes": source.parsed_nodes,
                "new_nodes": source.new_nodes,
                "sample": source.sample_size,
                "passed": source.sample_passed,
            }
            for source in accepted
        ],
        "rejected": [evaluation.as_record() for evaluation in evaluations if evaluation.reason],
        "duration_seconds": round(duration, 1),
    }


async def run_discovery(args: argparse.Namespace, deps: DiscoveryDeps) -> dict[str, Any]:
    started = time.monotonic()
    policy = DiscoveryPolicy(
        max_candidates=args.max_candidates,
        max_new_sources=args.max_new_sources,
        sample_size=args.sample_size,
        max_active_sources=args.max_active_sources,
    )
    now = datetime.now(UTC)
    today = args.today or datetime.now(CST).date()
    context = prepare_context(args, deps.client)

    print(
        f"[discovery] 配置：{context.active_sources} 个活跃源（上限 {policy.max_active_sources}），"
        f"池子 {len(context.pool_fingerprints)} 个节点（{' + '.join(context.pool_paths) or '无'}），"
        f"历史移除 {len(context.historical_removed)} 个 URL，黑名单合计 {len(context.blocked_urls)}"
    )

    candidates, stats = collect_candidates(deps.client, policy, now, context.blocked_urls)
    print(
        f"[discovery] 搜索：命中 {stats.get('repos_seen', 0)} 个仓库，"
        f"信誉门槛通过 {stats.get('repos_eligible', 0)} 个，待评估 {len(candidates)} 个 URL"
    )
    if deps.client.errors:
        print(f"[discovery] GitHub API 告警 {len(deps.client.errors)} 条：{deps.client.errors[:3]}")

    budget = capacity_remaining(context.active_sources, policy)
    if budget <= 0:
        print(f"[discovery] 活跃源已达上限或单次名额为 0，跳过评估（活跃 {context.active_sources}）")

    accepted: list[AcceptedSource] = []
    evaluations: list[Evaluation] = []
    taken_names = {str(entry.get("name") or "") for entry in context.entries if entry.get("name")}

    for index, candidate in enumerate(candidates, 1):
        if len(accepted) >= budget:
            print(f"[discovery] 本轮名额已满（{len(accepted)}/{budget}），停止评估剩余候选")
            break
        if time.monotonic() - started > args.deadline_seconds:
            print(f"[discovery] 超过时间预算 {args.deadline_seconds}s，停止评估剩余候选")
            break
        evaluation = await evaluate_candidate(
            candidate, deps, context.pool_fingerprints, policy, args.fetch_timeout
        )
        evaluations.append(evaluation)
        verdict = "accepted" if evaluation.reason is None else evaluation.reason
        print(
            f"[discovery] [{index}/{len(candidates)}] {candidate.url} "
            f"parsed={evaluation.parsed} new={evaluation.new_nodes} "
            f"sample={evaluation.sample_passed}/{evaluation.sample_size} → {verdict}",
            flush=True,
        )
        if evaluation.reason is not None:
            continue
        name = unique_source_name(build_source_name(candidate.repo, candidate.path), taken_names)
        taken_names.add(name)
        accepted.append(
            AcceptedSource(
                url=candidate.url,
                name=name,
                parsed_nodes=evaluation.parsed,
                new_nodes=evaluation.new_nodes,
                sample_size=evaluation.sample_size,
                sample_passed=evaluation.sample_passed,
            )
        )

    duration = time.monotonic() - started
    dry_run = not args.apply
    record = build_log_record(
        today=today,
        accepted=accepted,
        evaluations=evaluations,
        context=context,
        stats=stats,
        dry_run=dry_run,
        duration=duration,
    )
    written = False
    if not accepted:
        print("[discovery] 本轮没有达标的新源，不修改配置")
    elif dry_run:
        print(f"[discovery] dry run：将新增 {len(accepted)} 个源，未写盘（加 --apply 才会写入）")
        for source in accepted:
            print(f"[discovery]   + {source.name}: {source.url}")
    else:
        entries = [build_source_entry(source, today) for source in accepted]
        new_text = append_source_entries(context.config_text, entries)
        _verify_appended(new_text, entries)
        validate_candidate_config(context.config_path, new_text)
        atomic_write(context.config_path, new_text)
        write_discovery_log(Path(args.log), record)
        written = True
        print(
            f"[discovery] 已写入 {len(entries)} 个新源到 {context.config_path}，"
            f"日志 {args.log}，活跃源 {context.active_sources} → {context.active_sources + len(entries)}"
        )

    return {
        "status": "ok",
        "written": written,
        "policy": asdict(policy),
        "github_errors": list(deps.client.errors),
        **record,
    }


# ============================================================
# CLI
# ============================================================

def _fetch_source_text(url: str, timeout: int) -> Awaitable[tuple[bool, str, int]]:
    return fetch_text_validated(url, timeout=timeout, retries=1)


def make_node_tester(sb_path: str, concurrency: int, min_latency_ms: float, test_timeout: float) -> Callable[[Sequence[Node]], Awaitable[Sequence[bool]]]:
    async def _test(nodes: Sequence[Node]) -> Sequence[bool]:
        tester = SingBoxTester(
            sb_path=sb_path,
            concurrency=max(1, concurrency),
            min_latency_ms=min_latency_ms,
            test_one_timeout=test_timeout,
        )
        results = await tester.test_all(list(nodes))
        passed = {result.node.fingerprint() for result in results if result.success}
        return [node.fingerprint() in passed for node in nodes]

    return _test


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="每周自动发现新订阅源")
    parser.add_argument("--sources", default="config/sources.yaml")
    parser.add_argument("--pool-urls", action="append", default=[], help="现有池子快照（可重复），默认 output/all.urls")
    parser.add_argument("--log", default="output/source_discovery_log.json")
    parser.add_argument("--report", default="", help="可选的机器可读运行报告路径")
    parser.add_argument("--apply", action="store_true", help="真正写入 sources.yaml 与发现日志；默认 dry run")
    parser.add_argument("--today", type=date.fromisoformat, default=None, help="覆盖 discovered 日期（YYYY-MM-DD）")
    parser.add_argument("--repo", default="LeilaoMi/AutoMergePublicNodes-Optimized", help="读取历史黑名单的仓库")
    parser.add_argument("--repo-config-path", default="config/sources.yaml", help="仓库内配置文件路径")
    parser.add_argument("--history-commits", type=int, default=300, help="历史黑名单回溯的提交数上限")
    parser.add_argument("--max-candidates", type=int, default=15, help="单次最多评估的候选数")
    parser.add_argument("--max-new-sources", type=int, default=3, help="单次最多新增源数")
    parser.add_argument("--max-active-sources", type=int, default=120, help="活跃源总数硬上限")
    parser.add_argument("--sample-size", type=int, default=12, help="每个候选抽多少个节点真测")
    parser.add_argument("--fetch-timeout", type=int, default=15)
    parser.add_argument("--github-timeout", type=float, default=30.0)
    parser.add_argument("--singbox", default="./sing-box")
    parser.add_argument("--test-concurrency", type=int, default=8)
    parser.add_argument("--test-timeout", type=float, default=20.0)
    parser.add_argument("--min-latency", type=float, default=30.0, help="低于该延迟视为可疑节点（与主流水线一致）")
    parser.add_argument("--deadline-seconds", type=float, default=900.0, help="本轮总时间预算")
    parser.add_argument("--github-token", default="", help="默认读 GITHUB_TOKEN，其次 GH_TOKEN")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    token = args.github_token or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    client = GitHubClient(token=token or None, timeout=args.github_timeout)
    deps = DiscoveryDeps(
        client=client,
        fetch_text=_fetch_source_text,
        test_nodes=make_node_tester(args.singbox, args.test_concurrency, args.min_latency, args.test_timeout),
    )
    try:
        report = asyncio.run(run_discovery(args, deps))
    except DiscoveryError as exc:
        print(f"::error::{exc}", file=sys.stderr)
        return 1
    if args.report:
        report_path = Path(args.report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"[discovery] 完成：新增 {len(report['accepted'])} 个源，"
        f"评估 {len(report['accepted']) + len(report['rejected'])} 个候选，"
        f"耗时 {report['duration_seconds']}s，写入={'是' if report['written'] else '否'}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
