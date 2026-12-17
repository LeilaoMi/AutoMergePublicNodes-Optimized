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
import socket
import sys
import tempfile
import time
from collections import Counter
from collections.abc import Awaitable, Callable, Iterator, Mapping, Sequence
from dataclasses import asdict, dataclass, replace
from datetime import UTC, date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.discovery import (
    AcceptedSource,
    DiscoveryError,
    DiscoveryPolicy,
    FileContentError,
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
    rank_candidate_paths,
    repo_rejection_reason,
    select_sample,
    sources_list_is_valid,
    unique_source_name,
    url_rejection_reason,
)
from core.fetcher import fetch_text_validated
from core.filtering import is_ssrf_target
from core.parser import Node, parse_content
from core.tester import SingBoxTester, TestResult
from tools.validate_config import validate_sources

CST = timezone(timedelta(hours=8))

# 每周只查 3 组关键词；每组按最近更新排序取少量结果，控制 Search API 用量
SEARCH_QUERIES = (
    "v2ray subscription in:name,description fork:false archived:false",
    "clash subscription in:name,description fork:false archived:false",
    "free nodes subscription in:name,description fork:false archived:false",
)

# 工具只在本仓库根部运行，路径不用命令行传入：CLI 参数直通文件读写会把仓库写穿，
# 也让“从哪读问哪个池子”变成不可审计的变量。
SOURCES_PATH = Path("config/sources.yaml")
LOG_PATH = Path("output/source_discovery_log.json")
REPORT_PATH = Path("output/source_discovery_report.json")
POOL_CANDIDATES = (Path("output/all.urls"), Path("output/global.urls"))

# 池子按行切片解析，单片远小于 parser.MAX_PARSE_BYTES（10MB）的截断阈值
POOL_CHUNK_CHARS = 1_000_000

# 单个候选最多解析验证多少个池外节点：够 10 个就行，不必为几千个节点逐个等 DNS
VERIFY_TIMEOUT = 2.0

# README 兜底时最多看多少个白名单直链：已配置与信誉不达标的链接不占候选名额，
# 但扫描本身要有上限，否则一个堆满链接的 README 能换来无上限的 get_repo 请求
README_LINK_SCAN_LIMIT = 10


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
    verified_new: int = 0
    sample_size: int = 0
    sample_passed: int = 0
    ssrf_blocked: int = 0
    duration: float = 0.0

    def as_record(self) -> dict[str, Any]:
        return {
            "url": self.candidate.url,
            "repo": self.candidate.repo,
            "origin": self.candidate.origin,
            "reason": self.reason,
            "parsed": self.parsed,
            "new_nodes": self.new_nodes,
            "verified_new": self.verified_new,
            "sample": self.sample_size,
            "passed": self.sample_passed,
            "ssrf_blocked": self.ssrf_blocked,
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
    """读池子快照的全部节点指纹。

    `parse_content()` 对超过 10MB 的输入会截断，而池子只会越长越大；这里按行边界
    切片后再解析，保证整份快照都被覆盖，不会把池子里的尾部节点误当成净新增。
    """
    fingerprints: set[str] = set()
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for chunk in _split_lines(text, POOL_CHUNK_CHARS):
            fingerprints.update(node.fingerprint() for node in parse_content(chunk))
    return fingerprints


def _split_lines(text: str, limit: int) -> Iterator[str]:
    start = 0
    while start < len(text):
        end = min(start + limit, len(text))
        if end < len(text):
            cut = text.rfind("\n", start, end)
            if cut > start:
                end = cut + 1
        yield text[start:end]
        start = end


def resolve_pool_paths() -> list[Path]:
    """池子快照：优先线上全量池 output/all.urls，没有才退到仓库内的 verified 池。"""
    for path in POOL_CANDIDATES:
        if path.is_file():
            return [path]
    return []


def prepare_context(
    client: GitHubClient,
    *,
    repo: str,
    repo_config_path: str,
    history_commits: int,
) -> DiscoveryContext:
    config_path = SOURCES_PATH
    try:
        config_text = config_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise DiscoveryError(f"读取 {config_path} 失败：{exc}") from exc
    except UnicodeDecodeError as exc:
        raise DiscoveryError(f"读取 {config_path} 失败：文件不是合法的 UTF-8（{exc}）") from exc
    if not sources_list_is_valid(config_text):
        raise DiscoveryError(f"{config_path} 里没有可解析的 sources 列表")
    entries = load_sources_entries(config_text)
    current_urls = extract_source_urls(config_text)
    disabled_urls = disabled_source_urls(config_text)
    if history_commits <= 0:
        raise DiscoveryError("--history-commits 必须为正数，否则历史黑名单不完整")
    errors_before = len(client.errors)
    history = client.list_file_commits(repo, repo_config_path, history_commits)
    if len(client.errors) > errors_before:
        # 分页结构坏了或请求失败：拿到的只是部分历史，不能当“历史读完了”
        raise DiscoveryError(
            f"历史提交列表读取失败（{client.errors[errors_before]}），本轮不入库；"
            "请等下次定时运行重试"
        )
    if history.truncated:
        raise DiscoveryError(
            f"{repo_config_path} 的提交历史超过 {history_commits} 条没读完，"
            "黑名单无法保证完整，本轮不入库；请调大 --history-commits"
        )
    history_revisions: list[tuple[str, str]] = []
    for sha in history.shas:
        text = client.file_text(repo, repo_config_path, sha)
        if text:
            history_revisions.append((sha, text))
        if len(client.errors) > errors_before:
            break  # 不在注定失败的请求上继续等待
    if len(client.errors) > errors_before:
        # 历史读不全就不能确认哪些 URL 被移除过，宁可本轮不写，也不把死源捡回来
        raise DiscoveryError(
            f"历史黑名单读取失败（{client.errors[errors_before]}），本轮不入库；"
            "请等下次定时运行重试"
        )
    removed_urls = historical_removed_urls(history_revisions, config_text)
    pool_paths = resolve_pool_paths()
    pool_fingerprints = load_pool_fingerprints(pool_paths)
    if not pool_fingerprints:
        checked = ", ".join(str(path) for path in pool_paths) or "output/all.urls、output/global.urls 都不存在"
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


def _url_repo(url: str) -> str | None:
    """从白名单直链里取出 `owner/repo`；gist 与 jsDelivr 的非 gh 命名空间返回 None。

    主机归一化与 `url_rejection_reason` / `normalize_source_url` 保持一致（转小写、
    去掉尾点），否则 `cdn.jsdelivr.net./gh/owner/repo@main/sub.txt` 这种能过白名单的
    直链会把 `gh/owner` 当成仓库去做信誉检查。
    """
    try:
        parts = urlsplit(url)
    except ValueError:
        return None
    host = (parts.hostname or "").lower().rstrip(".")
    segments = [segment for segment in parts.path.split("/") if segment]
    if host == "gist.githubusercontent.com":
        return None  # gist 没有仓库元数据可查
    if host == "cdn.jsdelivr.net":
        if len(segments) < 3 or segments[0] != "gh":
            return None  # /npm/、/pkg/ 等命名空间不是 GitHub 仓库
        return f"{segments[1]}/{segments[2].split('@', 1)[0]}"
    if len(segments) < 2:
        return None
    # raw.githubusercontent.com：前两段就是 owner/repo，owner 恰好叫 gh 也不能当命名空间前缀
    return f"{segments[0]}/{segments[1]}"


def _repo_candidates(
    client: GitHubClient,
    repo: RepoInfo,
    policy: DiscoveryPolicy,
    seen: set[str],
    stats: Counter[str],
    now: datetime,
    repo_cache: dict[str, RepoInfo | None],
) -> list[Candidate]:
    """先看文件树里的订阅文件；一个都没有时退到 README 里的直链。"""
    if "/" in repo.default_branch:
        # raw 链接里带斜杠的分支名无法与路径区分，拼出来的 URL 会被白名单当成编码路径拒掉
        stats["branch-with-slash"] += 1
        return []
    paths = rank_candidate_paths(client.list_tree(repo.full_name, repo.default_branch))
    candidates: list[Candidate] = []
    for path in paths:
        if len(candidates) >= policy.max_files_per_repo:
            break
        url = build_raw_url(repo.full_name, repo.default_branch, path)
        reason = url_rejection_reason(url)
        if reason:
            # 拼出来就过不了白名单的文件（路径带空格、百分号编码等）不占名额，
            # 否则 `sub extra.yaml` 这种会把 `nodes.txt` 挤掉，连 README 兜底也轮不到
            stats[f"file-{reason.split(':')[0]}"] += 1
            continue
        key = normalize_source_url(url)
        if key in seen:
            stats["known-url"] += 1
            continue
        seen.add(key)
        candidates.append(Candidate(url=url, repo=repo.full_name, path=path, origin="tree"))
    if candidates:
        return candidates

    try:
        readme = client.file_text(repo.full_name, "README.md", repo.default_branch)
    except FileContentError:
        # README 只是没有可抓文件时的兜底来源：它读不完整就跳过这个仓库；
        # 历史黑名单那侧仍然 fail-closed（少读一条就可能把死源捡回来）
        stats["readme-unreadable"] += 1
        return candidates
    if not readme:
        return candidates
    for url in extract_whitelisted_urls(readme, README_LINK_SCAN_LIMIT):
        if len(candidates) >= policy.max_files_per_repo:
            break
        stats["readme-links-scanned"] += 1
        key = normalize_source_url(url)
        if key in seen:
            stats["known-url"] += 1
            continue
        # 先进 seen：同一轮里被信誉门槛拒掉的链接不必被后面几组关键词反复评审
        seen.add(key)
        target_repo = _url_repo(url)
        if target_repo is None:
            stats["readme-no-repo"] += 1
            continue
        if target_repo not in repo_cache:
            repo_cache[target_repo] = client.get_repo(target_repo)
        target = repo_cache[target_repo]
        if target is None:
            stats["readme-repo-unknown"] += 1
            continue
        # README 里的链接可能指向别家仓库，那边也得过同一套信誉门槛；
        # 已配置与信誉不达标的链接都不占名额，后面的合格链接照旧会被检查
        reason = repo_rejection_reason(target, now, policy)
        if reason:
            stats[f"readme-{reason.split(':')[0]}"] += 1
            continue
        owner = target_repo.split("/")[0]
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
    repo_cache: dict[str, RepoInfo | None] = {}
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
            repo_cache.setdefault(repo.full_name, repo)
            for candidate in _repo_candidates(client, repo, policy, seen, stats, now, repo_cache):
                if len(candidates) >= policy.max_candidates:
                    break
                candidates.append(candidate)
    return candidates, stats


# ============================================================
# 单个候选的判定
# ============================================================

async def _resolve_host_ips(host: str, port: int, timeout: float) -> list[str]:
    try:
        infos = await asyncio.wait_for(
            asyncio.get_running_loop().getaddrinfo(host, port, type=socket.SOCK_STREAM),
            timeout=timeout,
        )
    except (OSError, UnicodeError):
        # 非法主机名（如首标签超过 63 字符）抛 UnicodeError 不是 OSError；漏掉会穿出 gather()
        # 中止整轮，连失败报告都写成不了。解析不了就按“没解析到地址”剔除该节点。
        return []
    return [str(info[4][0]) for info in infos]


def _pin_node_to(node: Node, ip: str) -> Node:
    """复制节点并把 server 换成校验过的 IP，同时保住 WS / httpupgrade 的默认 Host。

    sing-box 在没有显式 Host 时用 `server:port` 当 Host；钉 IP 后如果不补回来，
    依赖 Host 路由的服务端会拒握手，好源会被误判成连不通。
    """
    raw = dict(node.raw)
    tls = raw.get("tls")
    if isinstance(tls, dict) and tls.get("enabled") and not str(tls.get("server_name") or "").strip():
        # 空 server_name 时 sing-box 用拨号地址做证书校验名，钉 IP 后必须补回原域名
        tls = dict(tls)
        tls["server_name"] = node.server
        raw["tls"] = tls
    transport = raw.get("transport")
    if isinstance(transport, dict):
        transport = dict(transport)
        kind = transport.get("type")
        if kind == "ws":
            headers = transport.get("headers")
            headers = dict(headers) if isinstance(headers, dict) else {}
            # Clash 的 ws-opts.headers 里 Host 可能小写，判断要不分大小写
            has_host = any(
                str(key).lower() == "host" and str(value).strip() for key, value in headers.items()
            )
            if not has_host:
                headers["Host"] = f"{node.server}:{node.server_port}"
            transport["headers"] = headers
        elif kind == "httpupgrade" and not str(transport.get("host") or "").strip():
            transport["host"] = node.server
        elif kind == "h2":
            hosts = transport.get("host")
            empty = not hosts or (isinstance(hosts, list) and not any(str(item).strip() for item in hosts))
            tls_enabled = isinstance(tls, dict) and bool(tls.get("enabled"))
            if empty and not tls_enabled:
                transport["host"] = [f"{node.server}:{node.server_port}"]
        raw["transport"] = transport
    return replace(node, server=ip, raw=raw)


async def _verify_public_nodes(
    nodes: Sequence[Node],
    limit: int,
    timeout: float = VERIFY_TIMEOUT,
    resolver: Callable[[str, int, float], Awaitable[list[str]]] = _resolve_host_ips,
) -> tuple[list[Node], int]:
    """逐个解析池外节点，只留下列表里能确认是公网地址的节点，并把 server 钉到该 IP。

    返回 (可测节点, 被剔除数)。只检查前 `limit` 个：确认够数就够，不必为几千个节点
    逐个等 DNS。解析失败或只解析到私网/回环/云元数据地址的节点不送测，也不计入净新增。
    """
    checked = list(nodes)[: max(limit, 1)]
    resolved = await asyncio.gather(*[resolver(node.server, node.server_port, timeout) for node in checked])
    verified: list[Node] = []
    dropped = 0
    for node, ips in zip(checked, resolved, strict=True):
        # 优先 IPv4：CI runner 多数没有 IPv6 出口，钉到 AAAA 会把可用节点测成不通
        public = [candidate for candidate in ips if not is_ssrf_target(candidate)]
        ip = next((candidate for candidate in public if ":" not in candidate), None)
        if ip is None:
            ip = public[0] if public else None
        if ip is None:
            dropped += 1
            continue
        verified.append(node if ip == node.server else _pin_node_to(node, ip))
    return verified, dropped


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
    evaluation.ssrf_blocked = assessment.ssrf_blocked
    if reason:
        evaluation.reason = reason
        evaluation.duration = time.monotonic() - started
        return evaluation

    verified, blocked = await _verify_public_nodes(assessment.unique_nodes, policy.verify_nodes)
    evaluation.ssrf_blocked += blocked
    evaluation.verified_new = len(verified)
    if len(verified) < policy.min_new_nodes:
        # 池外节点里能确认是公网的不到 10 个，不能靠缩水连通率分母过关
        evaluation.reason = f"too-few-verified-new-nodes:{len(verified)}<{policy.min_new_nodes}"
        evaluation.duration = time.monotonic() - started
        return evaluation

    sample = select_sample(verified, policy.sample_size)
    flags = await deps.test_nodes(sample)
    evaluation.sample_size = len(sample)
    evaluation.sample_passed = sum(1 for flag in list(flags)[: len(sample)] if flag)
    evaluation.reason = connectivity_rejection(evaluation.sample_passed, evaluation.sample_size, policy)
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


def _entry_snapshot(entry: Mapping[str, Any]) -> dict[str, str]:
    return {str(key): _comparable(value) for key, value in entry.items()}


def _verify_appended(
    config_text: str,
    entries: Sequence[Mapping[str, Any]],
    original_text: str | None = None,
) -> None:
    parsed = load_sources_entries(config_text)
    if len(parsed) < len(entries) or not entries:
        raise DiscoveryError("追加后的配置里找不到新增条目")
    if original_text is not None:
        # 已有条目必须逐条不变：新条目插进块标量中间这类问题，只核对新增项是发现不了的
        original = load_sources_entries(original_text)
        if [_entry_snapshot(item) for item in parsed[: len(original)]] != [
            _entry_snapshot(item) for item in original
        ]:
            raise DiscoveryError("追加新源时改动了已有条目，本次不写入")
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


def _prepare_log_temp(log_path: Path, log_text: str) -> Path:
    """把新日志写进同目录的独占临时文件，返回临时路径；写不进去抛 DiscoveryError。"""
    temp_log: Path | None = None
    try:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        # 每次写用独占创建的随机临时名：固定 `<log>.tmp` 会让本地并发的两个 --apply 进程
        # 互相覆盖/移走对方的临时文件，出现「甲的配置配上乙的日志」。
        fd, temp_name = tempfile.mkstemp(prefix=f".{log_path.name}.", suffix=".tmp", dir=log_path.parent)
        temp_log = Path(temp_name)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(log_text)
    except OSError as exc:
        if temp_log is not None:
            temp_log.unlink(missing_ok=True)
        raise DiscoveryError(f"发现日志无法写入 {log_path}（{exc}），本次未改动配置") from exc
    return temp_log


def write_apply_outputs(
    config_path: Path,
    original_text: str,
    new_text: str,
    log_path: Path,
    record: Mapping[str, Any],
) -> None:
    """`--apply` 的两份写入：先核对盘上配置，再把日志落到临时文件，最后才动配置。

    日志写不进去时（目录不可写、被同名文件占位）不能只把配置落盘：那个新源没有
    任何发现记录，重跑还会被当成“已知”跳过，日志永远补不上。Actions 那条路靠
    步骤失败挡在前面，本地 `--apply` 没这层保护，所以这次把日志先写进同目录的
    临时文件：写不进去就在动配置之前中止。配置写成功后再替换日志，替换失败才回滚。
    回滚前重读配置：写入之后人工改过的（比如把某个源设为 `enabled: false`）不能被
    旧文本盖掉，那种情况保留当前配置并提示人工核对。
    写入前重读一次配置：本轮评估期间人工改过的（停用、删除、手加源）也不能被旧文本覆盖。
    """
    log_text = dump_discovery_log(append_discovery_log(load_discovery_log(log_path), record))
    try:
        current_text = config_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise DiscoveryError(f"写入前无法重读 {config_path}：{exc}") from exc
    if current_text != original_text:
        raise DiscoveryError(
            f"{config_path} 在本轮评估期间被改动（可能有人手改了配置），本次不写入；请重跑 --apply"
        )
    temp_log = _prepare_log_temp(log_path, log_text)
    try:
        atomic_write(config_path, new_text)
    except OSError:
        temp_log.unlink(missing_ok=True)
        raise
    try:
        temp_log.replace(log_path)
    except OSError as exc:
        raise _rollback_config(config_path, original_text, new_text, exc) from exc
    finally:
        temp_log.unlink(missing_ok=True)


def _rollback_config(config_path: Path, original_text: str, new_text: str, log_error: OSError) -> DiscoveryError:
    """日志最终没落盘时回滚配置；但只在配置仍是本轮写出的版本时才回滚。"""
    try:
        current_text = config_path.read_text(encoding="utf-8")
    except OSError as read_exc:
        return DiscoveryError(
            f"发现日志写入失败（{log_error}），且无法重读 {config_path}（{read_exc}）："
            "请人工核对新增源与发现日志"
        )
    if current_text != new_text:
        return DiscoveryError(
            f"发现日志写入失败（{log_error}），且 {config_path} 在写入后又被改动："
            "保留当前配置未回滚，请人工核对本轮新增源与发现日志"
        )
    try:
        atomic_write(config_path, original_text)
    except OSError as rollback_exc:
        return DiscoveryError(
            f"发现日志写入失败（{log_error}），且回滚配置也失败（{rollback_exc}）："
            f"{config_path} 已被改动，请手工恢复"
        )
    return DiscoveryError(
        f"发现日志写入失败（{log_error}），已回滚 {config_path}，本轮不留无日志的新增源"
    )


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
        # 发现时快照：rebase 合入上游并发新增后，实际推送的活跃源可能比这个数多
        "active_sources_after": context.active_sources + (0 if dry_run else len(accepted)),
        "active_sources_counts_are_snapshot": True,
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


async def run_discovery(
    args: argparse.Namespace,
    deps: DiscoveryDeps,
    now: datetime | None = None,
) -> dict[str, Any]:
    started = time.monotonic()
    policy = DiscoveryPolicy(
        max_candidates=args.max_candidates,
        max_new_sources=args.max_new_sources,
        sample_size=args.sample_size,
        max_active_sources=args.max_active_sources,
    )
    now = now or datetime.now(UTC)
    today = args.today or datetime.now(CST).date()
    context = prepare_context(
        deps.client,
        repo=args.repo,
        repo_config_path=args.repo_config_path,
        history_commits=args.history_commits,
    )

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
            f"parsed={evaluation.parsed} new={evaluation.new_nodes}/{evaluation.verified_new} "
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
        _verify_appended(new_text, entries, context.config_text)
        validate_candidate_config(context.config_path, new_text)
        write_apply_outputs(context.config_path, context.config_text, new_text, LOG_PATH, record)
        written = True
        print(
            f"[discovery] 已写入 {len(entries)} 个新源到 {context.config_path}，"
            f"日志 {LOG_PATH}，活跃源 {context.active_sources} → {context.active_sources + len(entries)}"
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


def passed_flags(nodes: Sequence[Node], results: Sequence[TestResult]) -> list[bool]:
    """按对象身份回填真测结果。

    不能用 fingerprint：不同域名的节点钉到同一个公网 IP 后，协议/端口/UUID
    相同的节点指纹会重合，一个成功会被算到别的节点头上。
    """
    passed = {id(result.node) for result in results if result.success}
    return [id(node) in passed for node in nodes]


def make_node_tester(sb_path: str, concurrency: int, min_latency_ms: float, test_timeout: float) -> Callable[[Sequence[Node]], Awaitable[Sequence[bool]]]:
    async def _test(nodes: Sequence[Node]) -> Sequence[bool]:
        try:
            tester = SingBoxTester(
                sb_path=sb_path,
                concurrency=max(1, concurrency),
                min_latency_ms=min_latency_ms,
                test_one_timeout=test_timeout,
            )
        except OSError as exc:
            # 缺 sing-box/路径不可执行是可预期的运行失败：转成 DiscoveryError 才会写下本次失败报告
            raise DiscoveryError(f"sing-box 不可用（{sb_path}）：{exc}") from exc
        return passed_flags(nodes, await tester.test_all(list(nodes)))

    return _test


def write_failure_report(exc: DiscoveryError) -> None:
    """中止时写本次运行的失败报告。报告写不进去不影响退出码，只提醒一声。"""
    payload = {
        "status": "error",
        "error": str(exc),
        "generated_at": datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S"),
    }
    try:
        atomic_write(REPORT_PATH, json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    except OSError as write_exc:
        print(f"[discovery] 失败报告写入失败：{write_exc}", file=sys.stderr)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="每周自动发现新订阅源")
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
    parser.add_argument(
        "--deadline-seconds",
        type=float,
        default=900.0,
        help="超过该时长后不再启动新的候选评估；已在跑的候选会跑完（准备与搜索阶段不受此限）",
    )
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
        # 中止也要留一份当次报告：README 承诺单次报告每次运行都有（dry run 也有），
        # 否则 artifact 里第一次失败什么都看不到，只能去翻旧日志
        write_failure_report(exc)
        return 1
    except (OSError, UnicodeDecodeError) as exc:
        # 兜底：配置、日志、池子文件这类 IO 失败同样是“这一轮没跑完”，别只留 traceback
        failure = DiscoveryError(f"运行中止：{exc}")
        print(f"::error::{failure}", file=sys.stderr)
        write_failure_report(failure)
        return 1
    # 报告固定写到 output/ 下（已在 .gitignore 里排除），交给 Actions artifact 展示
    atomic_write(REPORT_PATH, json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(
        f"[discovery] 完成：新增 {len(report['accepted'])} 个源，"
        f"评估 {len(report['accepted']) + len(report['rejected'])} 个候选，"
        f"耗时 {report['duration_seconds']}s，写入={'是' if report['written'] else '否'}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
