#!/usr/bin/env python3
"""
autonodes - 主入口
功能流水线:
1) 抓取所有订阅源（异步并发）
2) 解析全协议节点（vmess/vless/trojan/ss/ssr/hysteria/hysteria2/tuic/anytls/socks5/http）
3) 去重 + TCP 预筛选
4) sing-box 真实代理测试（Karing 同源内核）
5) 综合评分排序，取 Top N
6) 生成多格式订阅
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
from dataclasses import replace
from pathlib import Path

# 让脚本能直接运行
sys.path.insert(0, str(Path(__file__).resolve().parent))

__version__ = "2.4.0"  # chunked output + protocol split + node stability + unlock detection + degraded mode

from core.fetcher import OVERALL_TIMEOUT_ERROR, fetch_all, load_sources
from core.filtering import filter_ssrf, is_ssrf_target, load_filter_rules, quality_prefilter
from core.geo import flag_for_server, geo_flag_map
from core.parser import Node
from core.path_safety import UnsafePathError, confine_child_file, confine_path
from core.readme_updater import update_readme_stats
from core.report import write_health_report
from core.sampling import network_bucket, protocol_priority, sample_for_real_test_weighted, select_diverse
from core.scoring import ScoreInput, ScoringConfig, calculate_score, calculate_score_breakdown, load_scoring_config
from core.stats import (
    build_source_scores,
    derived_source_identity,
    get_stable_nodes,
    load_audit_success_digests,
    load_historical_pass_rates,
    load_node_stability,
    load_source_dead_counts,
    load_source_observed_at,
    update_node_stability,
    update_trend_history,
    url_digest,
)


def source_identity(source) -> str:
    """按源名聚合每源统计；无名源用完整 URL 的稳定摘要（同前缀不同后缀不合并，也不暴露凭据）。"""
    if source.name:
        return source.name
    return derived_source_identity(source.url)


def write_stats_json(output_dir: str, stats: dict) -> None:
    """原子写入 stats.json（同目录独占临时文件再替换），中断时保留上一份完整历史。"""
    try:
        path = confine_path(output_dir) / "stats.json"
    except UnsafePathError:
        # 与 load_source_dead_counts 一致：--output-dir 允许指向工作目录/临时目录之外的可写目录，
        # 退回只允许写入该目录的直接子文件，仍拒绝 .. 与符号链接逃逸。
        path = confine_child_file(output_dir, "stats.json")
    # mkstemp 以 O_EXCL 独占创建随机名临时文件：不能被预置的同名符号链接/文件劫持
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=f".{path.name}.", suffix=".tmp")
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(stats, f, ensure_ascii=False, indent=2)
        os.replace(tmp, path)
    except BaseException:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise


def dedupe(nodes: list[Node]) -> list[Node]:
    seen = set()
    out = []
    for n in nodes:
        fp = n.fingerprint()
        if fp in seen:
            continue
        seen.add(fp)
        out.append(n)
    return out



def _starts_with_flag(tag: str) -> bool:
    return len(tag) >= 2 and all(0x1F1E6 <= ord(ch) <= 0x1F1FF for ch in tag[:2])


def build_output_nodes(valid: list[tuple], flag_map: dict[str, str], top_n: int) -> list[Node]:
    # 按端口 + 网段多样性限流选池（窗口为 top_n 的 3 倍保质量下限）：
    # 只按评分取前 top_n 时订阅会被同端口批量节点占满，整段被封即全灭
    selected = select_diverse(
        valid, top_n,
        lambda item: (item[0].server_port, network_bucket(item[0].server)),
    )
    output_nodes: list[Node] = []
    for n, lat, jit in selected:
        flag = flag_for_server(n.server, flag_map)
        prefix = f"{flag} " if flag else ""
        if lat > 0:
            jitter_str = f" +/-{jit:.0f}ms" if jit > 0 else ""
            new_tag = f"{prefix}[{lat:>5.1f}ms{jitter_str}] {n.tag}"
        else:
            new_tag = f"{prefix}{n.tag}"
        output_nodes.append(replace(n, tag=new_tag))
    return output_nodes


def apply_flag_prefixes(nodes: list[Node], flag_map: dict[str, str]) -> list[Node]:
    """给全量池节点名补国旗前缀（已有国旗的保持原名），供前端按地区筛选。"""
    out: list[Node] = []
    for n in nodes:
        flag = flag_for_server(n.server, flag_map)
        if flag and not _starts_with_flag(n.tag):
            out.append(replace(n, tag=f"{flag} {n.tag}"))
        else:
            out.append(n)
    return out




def is_plaintext_proxy(node: Node) -> bool:
    """明文 HTTP/SOCKS 代理：凭据与目标地址明文传输，且在国内极易被识别封锁。"""
    if node.type not in ("http", "socks"):
        return False
    tls = (node.raw or {}).get("tls") or {}
    return not (isinstance(tls, dict) and tls.get("enabled"))


# 连续保留上一轮的上限：超过后强制写入本轮结果，避免真实缩水时永远发布旧节点
MAX_PRESERVED_STREAK = 3


def previous_preserved_streak(output_dir: str, prefix: str) -> int:
    try:
        with open(Path(output_dir) / "stats.json", "r", encoding="utf-8") as f:
            guard = (json.load(f).get("output_guard") or {}).get(prefix) or {}
        return int(guard.get("preserved_streak", 0) or 0) if guard.get("preserved") else 0
    except (OSError, ValueError, TypeError, AttributeError):
        return 0


def count_existing_urls(output_dir: str, prefix: str) -> int:
    path = Path(output_dir) / f"{prefix}.urls"
    if not path.exists():
        return 0
    try:
        return sum(1 for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
    except Exception:
        return 0


def should_preserve_previous_output(new_count: int, previous_count: int, min_retain_ratio: float) -> bool:
    if previous_count <= 0 or min_retain_ratio <= 0:
        return False
    return new_count < previous_count * min_retain_ratio


def decide_output_action(
    proposed_count: int,
    previous_count: int,
    min_retain_ratio: float,
    preserved_streak: int,
    *,
    china_check_failed: bool = False,
    degraded_mode: bool = False,
) -> tuple[str, str | None]:
    """决定 verified/global 本轮写入策略：write / preserve / empty。"""
    if degraded_mode:
        return ("preserve", "degraded_mode") if previous_count > 0 else ("empty", "degraded_mode")
    if china_check_failed:
        return ("preserve", "china_check_failed") if previous_count > 0 else ("empty", "china_check_failed")
    if previous_count > 0 and preserved_streak < MAX_PRESERVED_STREAK and should_preserve_previous_output(
        proposed_count, previous_count, min_retain_ratio
    ):
        return "preserve", "min_retain_ratio"
    return "write", None


async def _resolve_safe_ips(server: str, port: int, timeout: float) -> tuple[str, list[str]]:
    """解析一次并返回可连接 IP；status 为 ok/ssrf/error，后续直接连 IP 避免二次解析窗口。"""
    try:
        infos = await asyncio.wait_for(
            asyncio.get_running_loop().getaddrinfo(
                server, port, type=socket.SOCK_STREAM),
            timeout=timeout)
    except Exception:
        return "error", []
    ips: list[str] = []
    for info in infos:
        ip = str(info[4][0])
        if is_ssrf_target(ip):
            return "ssrf", []
        if ip not in ips:
            ips.append(ip)
    if not ips:
        return "error", []
    return "ok", ips


async def tcp_check_batch(
    nodes: list[Node],
    concurrency: int = 200,
    timeout: float = 3.0,
    error_counts: dict[str, int] | None = None,
) -> list[tuple[Node, float, str]]:
    """快速 TCP 预筛选：返回 [(node, tcp_latency_ms, verified_ip)]，按延迟升序。

    可选 error_counts 用于记录失败异常类型，便于 stats/health report 定位网络问题。
    """
    queue: asyncio.Queue[Node] = asyncio.Queue()
    for n in nodes:
        queue.put_nowait(n)

    ok: list[tuple[Node, float, str]] = []
    errors = error_counts if error_counts is not None else {}

    async def _worker():
        while True:
            try:
                n = queue.get_nowait()
            except asyncio.QueueEmpty:
                return
            t0 = time.perf_counter()
            writer = None
            try:
                # SSRF 纵深防御：只解析一次并校验全部 IP，然后直接连接已校验的 IP，
                # 消除先 getaddrinfo 再 open_connection 二次解析的 DNS rebinding 时间窗。
                status, ips = await _resolve_safe_ips(n.server, n.server_port, timeout)
                if status == "ssrf":
                    errors["SSRFBlocked"] = errors.get("SSRFBlocked", 0) + 1
                    continue
                if status != "ok":
                    errors["ResolutionError"] = errors.get("ResolutionError", 0) + 1
                    continue
                last_exc: Exception | None = None
                for ip in ips:
                    try:
                        fut = asyncio.open_connection(ip, n.server_port)
                        _, writer = await asyncio.wait_for(fut, timeout=timeout)
                        lat_ms = (time.perf_counter() - t0) * 1000
                        ok.append((n, lat_ms, ip))
                        last_exc = None
                        break
                    except Exception as exc:
                        last_exc = exc
                if last_exc is not None:
                    key = type(last_exc).__name__
                    errors[key] = errors.get(key, 0) + 1
            except Exception as exc:
                key = type(exc).__name__
                errors[key] = errors.get(key, 0) + 1
            finally:
                if writer:
                    writer.close()
                    try:
                        await writer.wait_closed()
                    except Exception:
                        pass
                queue.task_done()

    worker_count = min(max(concurrency, 1), len(nodes))
    if worker_count > 0:
        await asyncio.gather(*[asyncio.create_task(_worker()) for _ in range(worker_count)])
    ok.sort(key=lambda x: x[1])
    return ok


def score_test_results(
    results: list,
    *,
    node_source_map: dict[str, str],
    tcp_latency: dict[str, float],
    protocol_rates: dict[str, float],
    source_rates: dict[str, float],
    scoring_config: ScoringConfig,
    stability_data: dict[str, dict[str, object]],
    stable_fingerprints: set[str],
) -> list[tuple]:
    """给真测通过的结果打分并按 (分数降序, 延迟升序) 排序。"""
    scored: list[tuple] = []
    for r in results:
        if not r.success:
            continue
        fp = r.node.fingerprint()
        src_name = node_source_map.get(fp, "unknown")
        score_input = ScoreInput(
            latency_ms=r.latency_ms,
            jitter_ms=r.jitter_ms,
            tcp_latency_ms=tcp_latency.get(fp, 0),
            protocol=r.node.type,
            source=src_name,
            protocol_rates=protocol_rates,
            source_rates=source_rates,
            speed_kbps=getattr(r, "speed_kbps", 0),
            fingerprint_resistance=getattr(r, "fingerprint_resistance_score", 0.0),
        )
        score = calculate_score(score_input, scoring_config)
        breakdown = calculate_score_breakdown(score_input, scoring_config)
        # Stability bonus: 连续多轮通过的节点更值得信赖, 给予评分加成
        stability_bonus = 0.0
        if fp in stable_fingerprints:
            # 连续通过 2 轮 +2, 3 轮 +3, 上限 +5 (满分 100 内)
            raw_count = stability_data.get(fp, {}).get("consecutive_pass", 0) if stability_data else 0
            stability_count = int(raw_count) if isinstance(raw_count, (int, float, str)) else 0
            stability_bonus = min(5.0, float(stability_count))
            score = round(score + stability_bonus, 2)
        scored.append((r.node, r.latency_ms, r.jitter_ms, score, src_name, breakdown, r, stability_bonus))
    scored.sort(key=lambda x: (-x[3], x[1]))
    return scored


async def run(args):
    t0 = time.time()
    stage_durations: dict[str, float] = {}
    stage_start = t0
    print("╔══════════════════════════════════════════════╗")
    print("║  autonodes - 自动节点聚合 + 真实测试        ║")
    print("╚══════════════════════════════════════════════╝\n")

    # 1) 加载订阅源
    sources = load_sources(args.sources)
    identities = [source_identity(s) for s in sources]
    if len(set(identities)) != len(identities):
        # 用户配置的名称与无名来源的派生标识共用 stats 键空间：冲突会把一条源的计数/摘要写到另一条上
        raise ValueError("来源标识重复：请检查源名称是否与无名来源的派生标识（url:<摘要>）冲突")
    enabled_sources = [s for s in sources if s.enabled]
    scoring_rules_path = getattr(args, "scoring_rules", "config/scoring.yaml")
    scoring_config = load_scoring_config(scoring_rules_path)
    protocol_rates, source_rates = load_historical_pass_rates(args.output_dir)
    current_digests = {source_identity(s): url_digest(s.url) for s in sources}
    previous_source_dead = load_source_dead_counts(args.output_dir, current_digests)
    previous_source_observed = load_source_observed_at(args.output_dir, current_digests)
    # 本轮审计先于主流程运行：审计确认成功的同一 URL 应打断上一轮主流程的失败链
    audit_success_digests = load_audit_success_digests(args.output_dir)
    for name, digest in current_digests.items():
        if digest in audit_success_digests:
            previous_source_dead[name] = 0
    if len(enabled_sources) != len(sources):
        print(f"[1/6] 加载 {len(sources)} 个订阅源（启用 {len(enabled_sources)} 个）")
    else:
        print(f"[1/6] 加载 {len(sources)} 个订阅源")
    if protocol_rates or source_rates:
        print(f"      历史通过率: {len(source_rates)} 个源, {len(protocol_rates)} 个协议")

    # 2) 抓取
    print(f"[2/6] 异步抓取（并发 {args.fetch_concurrency}，总超时 {args.fetch_overall_timeout}s）...")
    fr_list = await fetch_all(
        sources,
        concurrency=args.fetch_concurrency,
        timeout=args.fetch_timeout,
        overall_timeout=args.fetch_overall_timeout,
    )
    stage_durations["fetch"] = round(time.time() - stage_start, 1)
    stage_start = time.time()

    total_raw = sum(len(r.nodes) for r in fr_list)
    healthy = sum(1 for r in fr_list if r.success and len(r.nodes) > 0)
    print(f"      抓取完成: {healthy}/{len(sources)} 源有节点, 共 {total_raw} 个原始节点")
    print(f"[funnel] stage=fetch in=0 out={total_raw}")

    all_nodes: list[Node] = []
    proto_count: dict[str, int] = {}
    source_nodes: dict[str, int] = {}
    source_dead_counts: dict[str, int] = {}
    source_fetch_errors: dict[str, str] = {}
    source_observed_at: dict[str, str] = {}
    observed_now = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
    # 跟踪每个节点来自哪个 source（用于 per-source 通过率统计）
    node_source_map: dict[str, str] = {}  # fingerprint -> source_name
    for r in fr_list:
        src_name = source_identity(r.source)
        source_nodes[src_name] = source_nodes.get(src_name, 0) + len(r.nodes)
        source_fetch_errors[src_name] = str(getattr(r, "error", "") or "")
        if not r.success or len(r.nodes) == 0:
            if getattr(r, "error", "") == OVERALL_TIMEOUT_ERROR:
                # 批次总超时不是源自身的失败证据：保留上次连续死亡计数与最近一次决定性观测时间，不推进停用
                source_dead_counts[src_name] = previous_source_dead.get(src_name, 0)
                source_observed_at[src_name] = previous_source_observed.get(src_name, "")
            else:
                source_dead_counts[src_name] = previous_source_dead.get(src_name, 0) + 1
                source_observed_at[src_name] = observed_now
        else:
            source_observed_at[src_name] = observed_now
        for n in r.nodes:
            all_nodes.append(n)
            proto_count[n.type] = proto_count.get(n.type, 0) + 1
            node_source_map.setdefault(n.fingerprint(), src_name)

    # 3) 去重
    nodes = dedupe(all_nodes)
    dedup_pool = list(nodes)  # 保存完整 deduped 池(8K+),供 all.* 输出

    # GeoIP 国旗映射
    print("      GeoIP 查询（batch ip-api.com）...")
    flag_map = await geo_flag_map(all_nodes)
    stage_durations["geo"] = round(time.time() - stage_start, 1)
    stage_start = time.time()
    print(f"      国旗映射: {len(flag_map)} 个 IP")

    print(f"[3/6] 去重: {len(all_nodes)} -> {len(nodes)}")
    print(f"[funnel] stage=dedup in={len(all_nodes)} out={len(nodes)}")
    for k, v in sorted(proto_count.items(), key=lambda x: -x[1]):
        print(f"        {k:14s}: {v}")

    # 3.4) SSRF 防投毒（无条件执行，不受 --no-quality-filter 影响）
    nodes, ssrf_dropped = filter_ssrf(nodes)
    if ssrf_dropped > 0:
        print(f"[3.4] SSRF 拦截: 剔除 {ssrf_dropped} 个指向私有/元数据地址的节点")

    filter_rule_hits: dict[str, int] = {}
    # 3.5) 质量预过滤 (可选)
    if args.quality_filter:
        before = len(nodes)
        filter_rules = load_filter_rules(args.filter_rules)
        nodes, filter_rule_hits = quality_prefilter(nodes, max_per_server=args.max_per_server, rules=filter_rules, protocol_priority=protocol_priority)
        mode = str(filter_rules.get("mode", "block"))
        hit_summary = ", ".join(f"{k}={v}" for k, v in sorted(filter_rule_hits.items(), key=lambda x: -x[1])[:5])
        suffix = f"；规则命中: {hit_summary}" if hit_summary else ""
        if args.max_per_server > 0:
            print(f"[3.5] 质量过滤（配置规则 mode={mode} + 同 server 限 {args.max_per_server}）: {before} -> {len(nodes)}{suffix}")
        else:
            print(f"[3.5] 质量过滤（配置规则 mode={mode}, 同 server 不限）: {before} -> {len(nodes)}{suffix}")
    else:
        print("[3.5] 跳过质量过滤（输出全部去重节点）")

    # 4) TCP 预筛选
    tcp_errors: dict[str, int] = {}
    verified_ips: dict[str, str] = {}
    if args.tcp_check:
        print(f"[4/6] TCP 预筛选（并发 {args.tcp_concurrency}, 超时 {args.tcp_timeout}s）...")
        tcp_results = await tcp_check_batch(nodes, args.tcp_concurrency, args.tcp_timeout, tcp_errors)
        stage_durations["tcp"] = round(time.time() - stage_start, 1)
        stage_start = time.time()
        nodes_tcp_reachable = len(tcp_results)  # TCP 真实可达数(下采样前)
        print(f"      TCP 可达: {nodes_tcp_reachable}")
        print(f"[funnel] stage=tcp out={nodes_tcp_reachable}")
        if tcp_errors:
            _tcp_top = sorted(tcp_errors.items(), key=lambda x: -x[1])[:5]
            print(f"      TCP 失败 Top: {', '.join(f'{k}={v}' for k, v in _tcp_top)}")
        nodes = [n for n, _, _ in tcp_results]
        tcp_latency = {n.fingerprint(): lat for n, lat, _ in tcp_results}
        verified_ips = {n.fingerprint(): ip for n, _, ip in tcp_results}
    else:
        print("[4/6] 跳过 TCP 预筛选")
        tcp_latency = {}
        stage_durations["tcp"] = 0.0
        stage_start = time.time()

    # 限制送入真实测试的数量（控制时间）
    if args.test_limit > 0 and len(nodes) > args.test_limit:
        before_sample = len(nodes)
        nodes = sample_for_real_test_weighted(nodes, tcp_latency, args.test_limit, node_source_map, protocol_rates, source_rates)
        print(f"      下采样: {before_sample} -> {len(nodes)}（协议基础探索 + 历史通过率加权）")

    # 4.5) lightweight probe 轻量探活（可选）
    nodes_before_probe = len(nodes)  # TCP 后、probe 前的节点数
    probe_error_top = []  # 防御性初始化：nodes 为空时 580 行引用不崩溃
    if args.lightweight_probe and args.real_test and nodes:
        from core.tester import SingBoxTester
        print(f"[4.5/6] 轻量探活（并发 {args.probe_concurrency}, 超时 {args.probe_timeout}s）...")
        probe_tester = SingBoxTester(
            sb_path=args.singbox,
            concurrency=args.probe_concurrency,
            startup_wait=args.probe_startup_wait,
            request_timeout=args.probe_timeout,
            min_latency_ms=0,
            probe_only=True,
            verified_ips=verified_ips,
        )
        probe_results = await probe_tester.test_all(nodes, progress_every=100)
        probe_pass_fps = {r.node.fingerprint() for r in probe_results if r.success}
        before_probe = len(nodes)
        nodes = [n for n in nodes if n.fingerprint() in probe_pass_fps]
        stage_durations["probe"] = round(time.time() - stage_start, 1)
        stage_start = time.time()
        print(f"      探活通过: {len(nodes)}/{before_probe}")
        print(f"[funnel] stage=probe in={before_probe} out={len(nodes)}")
        # 记录 probe 失败原因分布, 填补可观测性空白
        probe_error_counts: dict[str, int] = {}
        for r in probe_results:
            if not r.success and r.error:
                key = r.error.split(":")[0] if ":" in r.error else r.error
                probe_error_counts[key] = probe_error_counts.get(key, 0) + 1
        probe_error_top = sorted(probe_error_counts.items(), key=lambda x: -x[1])[:10]
        if probe_error_top:
            print(f"      探活失败 Top: {', '.join(f'{k}={v}' for k, v in probe_error_top)}")
    nodes_after_probe = len(nodes)  # probe 后的节点数

    # 5) 真实代理测试（sing-box）
    valid: list[tuple] = []  # verified 候选 [(node, latency_ms, jitter_ms)]，只含首次全量通过
    scored_valid: list[tuple] = []  # 全部真测通过（含 cn-block 复测）[(node, latency, jitter, score, source, breakdown, result, bonus)]
    results = []  # 保存全部测试结果（含失败），供统计使用
    cn_block_retry_success_fps: set[str] = set()
    real_test_passed = False
    global_real_test_passed = False
    real_ok_count = 0
    if args.real_test and nodes:
        from core.tester import SingBoxTester
        print(f"[5/6] sing-box 真实代理测试（并发 {args.test_concurrency}）...")
        tester = SingBoxTester(
            sb_path=args.singbox,
            concurrency=args.test_concurrency,
            startup_wait=args.startup_wait,
            request_timeout=args.test_timeout,
            min_latency_ms=args.min_latency,
            verified_ips=verified_ips,
        )
        results = await tester.test_all(nodes)

        # cn-block 复测：复测结果替换首次失败记录，与首次通过节点共用同一套评分与 top_n 排序
        cn_block_retry_fps: set[str] = set()
        if args.global_output and results:
            cn_block_nodes = [r.node for r in results if not r.success and r.error.startswith("cn-block:")]
            if cn_block_nodes:
                print(f"      Global 兼顾复测（跳过百度连通）: {len(cn_block_nodes)} 个...")
                global_tester = SingBoxTester(
                    sb_path=args.singbox,
                    concurrency=args.test_concurrency,
                    startup_wait=args.startup_wait,
                    request_timeout=args.test_timeout,
                    min_latency_ms=args.min_latency,
                    skip_target_kinds={"cn-block"},
                    verified_ips=verified_ips,
                )
                retry_results = await global_tester.test_all(cn_block_nodes)
                retry_by_fp = {r.node.fingerprint(): r for r in retry_results}
                cn_block_retry_fps = {n.fingerprint() for n in cn_block_nodes}
                cn_block_retry_success_fps = {fp for fp, r in retry_by_fp.items() if r.success}
                results = [
                    retry_by_fp.get(r.node.fingerprint(), r)
                    if (not r.success and r.error.startswith("cn-block:")) else r
                    for r in results
                ]
                print(f"      Global 追加可用: {len(cn_block_retry_success_fps)}/{len(cn_block_nodes)}")

        # Load node stability for scoring boost
        stability_data = load_node_stability(args.output_dir)
        stable_fingerprints = set(get_stable_nodes(stability_data, min_consecutive=2)) if stability_data else set()

        scored_valid = score_test_results(
            results,
            node_source_map=node_source_map,
            tcp_latency=tcp_latency,
            protocol_rates=protocol_rates,
            source_rates=source_rates,
            scoring_config=scoring_config,
            stability_data=stability_data,
            stable_fingerprints=stable_fingerprints,
        )
        # verified 只看首次全量通过；cn-block 复测通过只进 global
        valid = [
            (n, lat, jit) for n, lat, jit, _, _, _, _, _ in scored_valid
            if n.fingerprint() not in cn_block_retry_fps
        ]
        real_test_passed = bool(valid)
        global_real_test_passed = bool(scored_valid)
        real_ok_count = len(scored_valid)
        # E2 回测数据：记录每轮的完整打分明细，供权重调优分析
        try:
            import json as _json
            _details = []
            for n, lat, jit, score, src, bd, r, sbonus in scored_valid:
                _details.append({
                    "fingerprint": n.fingerprint(),
                    "protocol": n.type,
                    "source": src,
                    "latency_ms": lat,
                    "jitter_ms": jit,
                    "tcp_latency_ms": tcp_latency.get(n.fingerprint(), 0),
                    "speed_kbps": getattr(r, "speed_kbps", 0),
                    "score": score,
                    "stability_bonus": sbonus,
                    "breakdown": bd,
                })
            with open(f"{args.output_dir}/score_details.json", "w") as _f:
                _json.dump({"updated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                            "count": len(_details), "nodes": _details}, _f)
        except Exception as _e:
            print(f"      score_details 写入失败（{type(_e).__name__}），不影响主流程")
        print(f"      真实可用: {real_ok_count}/{len(nodes)}")
        print(f"[funnel] stage=real_test in={len(nodes)} out={real_ok_count}")
        if scored_valid:
            print(f"      最快: {scored_valid[0][1]:.1f}ms  最慢: {scored_valid[-1][1]:.1f}ms")
        # real_test 计时包含评分循环 + cn-block 复测（之前在 test_all 后提前结算，归属错误）
        stage_durations["real_test"] = round(time.time() - stage_start, 1)
        stage_start = time.time()
    else:
        print("[5/6] 跳过真实测试")
        stage_durations["real_test"] = 0.0
        stage_start = time.time()

    # 明文 HTTP/SOCKS 不进入 verified/global（all.* 仍保留完整池）；按唯一节点累计，
    # 避免同一节点在真测通过集与降级 TCP 集里各计一次
    plaintext_dropped_fps: set[str] = set()
    if scored_valid:
        plaintext_dropped_fps.update(t[0].fingerprint() for t in scored_valid if is_plaintext_proxy(t[0]))
        scored_valid = [t for t in scored_valid if not is_plaintext_proxy(t[0])]
        valid = [v for v in valid if not is_plaintext_proxy(v[0])]
    elif valid:
        plaintext_dropped_fps.update(n.fingerprint() for n, _, _ in valid if is_plaintext_proxy(n))
        valid = [v for v in valid if not is_plaintext_proxy(v[0])]
    if args.real_test and nodes:
        # 剔除明文代理后重新判定通过状态：若唯一通过的是明文 HTTP/SOCKS，两个输出都按
        # 零通过走降级保护，避免 global 的 degraded 保护被已剔除的复测结果解除。
        real_test_passed = bool(valid)
        global_real_test_passed = bool(scored_valid)

    # TCP 延迟只保留为"是否可达"信息, 不参与延迟排序. 真测 0 通过时降级.
    degraded_mode = False
    verified_degraded_mode = False
    if real_test_passed:
        pass
    elif not args.real_test:
        # 用户主动跳过真测, 用 TCP 延迟填充 (向后兼容)
        tcp_valid = sorted(
            [(n, tcp_latency.get(n.fingerprint(), 0), 0.0) for n in nodes],
            key=lambda x: x[1],
        )
        plaintext_dropped_fps.update(n.fingerprint() for n, _, _ in tcp_valid if is_plaintext_proxy(n))
        valid = [v for v in tcp_valid if not is_plaintext_proxy(v[0])]
        print(f"[5/6] TCP 模式: {len(valid)} 节点")
    elif global_real_test_passed:
        # 首次全量真测 0 通过但 cn-block 复测有通过：verified 走零通过保护，global 仍写复测结果
        verified_degraded_mode = True
        print("      首次全量真测 0 通过 — verified 走零通过保护，global 仅写入复测通过节点")
    else:
        # 真测 0 成功: 降级到 TCP 模式, 避免用户订阅完全变空
        err_counter: dict[str, int] = {}
        for r in results:
            if not r.success and r.error:
                key = r.error[:60]
                err_counter[key] = err_counter.get(key, 0) + 1
        top_errs = sorted(err_counter.items(), key=lambda x: -x[1])[:5]
        print("      ⚠️ 真测 0 通过 — 降级到 TCP 模式")
        for err, cnt in top_errs:
            print(f"        [{cnt}×] {err}")
        global _REAL_TEST_FAIL_REASONS
        _REAL_TEST_FAIL_REASONS = dict(err_counter)
        # 降级: 用 TCP 可达节点填充输出
        tcp_valid = sorted(
            [(n, tcp_latency.get(n.fingerprint(), 0), 0.0) for n in nodes],
            key=lambda x: x[1],
        )
        plaintext_dropped_fps.update(n.fingerprint() for n, _, _ in tcp_valid if is_plaintext_proxy(n))
        valid = [v for v in tcp_valid if not is_plaintext_proxy(v[0])]
        degraded_mode = True
        verified_degraded_mode = True
        print(f"      降级输出 {len(valid)} 个 TCP 可达节点 (未经真测验证)")
    plaintext_dropped = len(plaintext_dropped_fps)
    verified_degraded = degraded_mode or verified_degraded_mode
    if plaintext_dropped:
        print(f"      剔除明文 HTTP/SOCKS 代理: {plaintext_dropped} 个")

    # 真实测试失败原因统计 — 让 stats.json 自带诊断
    from core.tester import build_error_detail
    real_test_errors: dict[str, int] = {}
    real_test_error_details_counter: dict[str, int] = {}
    real_test_error_structured_counter: dict[tuple, dict[str, object]] = {}
    for r in results if args.real_test else []:
        if r.success:
            continue
        error = r.error or "unknown"
        detail = r.error_detail or build_error_detail(error)
        target = str(detail.get("target", error.split(":", 1)[0]))
        reason = str(detail.get("reason", "unknown"))
        err_key = target
        real_test_errors[err_key] = real_test_errors.get(err_key, 0) + 1
        detail_key = error[:120]
        real_test_error_details_counter[detail_key] = real_test_error_details_counter.get(detail_key, 0) + 1
        struct_key = (target, reason, str(detail.get("status", detail.get("value", ""))))
        row = real_test_error_structured_counter.setdefault(struct_key, {
            "target": target,
            "reason": reason,
            "status": detail.get("status"),
            "value": detail.get("value"),
            "count": 0,
        })
        row["count"] = int(row["count"]) + 1
    real_test_error_details = [
        {"error": error, "count": count}
        for error, count in sorted(real_test_error_details_counter.items(), key=lambda x: -x[1])[:10]
    ]
    real_test_error_structured = sorted(
        real_test_error_structured_counter.values(),
        key=lambda row: -int(row.get("count", 0)),
    )[:20]

    # 取 Top N 并改名加入延迟。构造新 Node，避免污染 all.* 的原始去重池。
    # §2.1 tag 不再在 main.py 截断 30 字符, 留给 generator._clamp_tag 统一处理
    # 国内可达性检查：海外 CI 测的是"节点能力"，GlobalPing 补"中国用户连得上"视角
    china_reachable_count = 0
    china_unreachable_count = 0
    china_unknown_count = 0
    china_cache_hits = 0
    # 国内检查完全失败时，verified 优先保留上一轮（避免把未经国内验证的节点当作 verified 发布）
    china_check_failed = False
    # 海外真测通过的完整列表：global.* 以它为准，国内检查只决定 verified.*
    overseas_valid = list(valid)
    gen_start = time.time()
    if getattr(args, 'china_check', False) and valid and not degraded_mode:
        print(f"[5.5/6] 国内可达性检查（GlobalPing）: {len(valid)} 个候选...")
        try:
            from core.globalping import check_china_reachability
            china_map = await check_china_reachability(
                valid, max_checks=getattr(args, "china_check_max", 200),
                cache_path=os.path.join(args.output_dir, "china_cache.json"))
            china_valid = [(n, lat, jit) for n, lat, jit in valid if china_map.get(n.fingerprint()) is True]
            china_reachable_count = len(china_valid)
            china_unreachable_count = sum(1 for n, _, _ in valid if china_map.get(n.fingerprint()) is False)
            china_unknown_count = len(valid) - china_reachable_count - china_unreachable_count
            print(f"      国内可达: {china_reachable_count}, 不可达: {china_unreachable_count}, 未知: {china_unknown_count}")
            china_cache_hits = int(getattr(check_china_reachability, "last_cache_hits", 0) or 0)
            if china_valid:
                valid = china_valid
            else:
                china_check_failed = True
                print("      警告：没有国内实测可达的节点（可能是 GlobalPing 故障或额度用完）")
        except Exception as e:
            china_check_failed = True
            print(f"      国内检查失败（{e}）")
    stage_durations["china_check"] = round(time.time() - gen_start, 1)
    gen_start = time.time()
    stage_start = time.time()  # generate 只计文件写入，不含 china_check（去双重计数）
    # top 与 build_output_nodes 用同一套多样性选池，stats 的延迟统计才对得上实际输出
    top = select_diverse(
        valid, args.top_n,
        lambda item: (item[0].server_port, network_bucket(item[0].server)),
    )
    final_nodes = build_output_nodes(top, flag_map, args.top_n)
    # global = 全部海外真测通过 + 跳过百度复测通过（不受国内检查影响），共用一套评分排序后取 top_n
    if scored_valid:
        global_valid = [(n, lat, jit) for n, lat, jit, _, _, _, _, _ in scored_valid]
    else:
        global_valid = overseas_valid
    global_nodes = build_output_nodes(global_valid, flag_map, args.top_n)

    # 6) 生成输出
    print("[6/6] 生成订阅文件...")
    from core.generator import write_chunked_outputs, write_outputs, write_protocol_outputs, write_region_outputs

    output_guard: dict[str, dict[str, object]] = {}

    previous_verified = count_existing_urls(args.output_dir, "verified")
    proposed_verified = len([n for n in final_nodes if n])
    verified_streak = previous_preserved_streak(args.output_dir, "verified")
    verified_action, verified_reason = decide_output_action(
        proposed_verified, previous_verified, args.min_retain_ratio, verified_streak,
        china_check_failed=china_check_failed, degraded_mode=verified_degraded,
    )
    if verified_action == "preserve":
        n_top = previous_verified
        output_guard["verified"] = {
            "preserved": True,
            "preserved_streak": verified_streak + 1,
            "reason": verified_reason,
            "previous_count": previous_verified,
            "proposed_count": proposed_verified,
            "min_retain_ratio": args.min_retain_ratio,
        }
        print(f"      verified.* 保留上一轮: {previous_verified}（原因: {verified_reason}，本轮候选 {proposed_verified}）")
    else:
        verified_nodes = [] if verified_action == "empty" else final_nodes
        _w0 = time.time()
        n_top = write_outputs(verified_nodes, args.output_dir, prefix="verified", repo_path=args.repo, branch=args.branch)
        # P0: 分块输出 (verified)
        write_chunked_outputs(verified_nodes, args.output_dir, prefix="verified",
                             repo_path=args.repo, branch=args.branch, chunk_size=100, flag_map=flag_map)
        # P1: 协议分文件输出 (verified)
        stage_durations["write_verified"] = round(time.time() - _w0, 1)
        write_protocol_outputs(verified_nodes, args.output_dir, prefix="verified",
                              repo_path=args.repo, branch=args.branch, flag_map=flag_map)
        output_guard["verified"] = {"preserved": False, "previous_count": previous_verified, "proposed_count": n_top}
        if verified_reason:
            output_guard["verified"]["reason"] = verified_reason

    global_extra_from_cn_block = 0
    if args.global_output:
        previous_global = count_existing_urls(args.output_dir, "global")
        proposed_global = len([n for n in global_nodes if n])
        global_streak = previous_preserved_streak(args.output_dir, "global")
        global_action, global_reason = decide_output_action(
            proposed_global, previous_global, args.min_retain_ratio, global_streak,
            degraded_mode=degraded_mode,
        )
        if global_action == "preserve":
            n_global = previous_global
            output_guard["global"] = {
                "preserved": True,
                "preserved_streak": global_streak + 1,
                "reason": global_reason,
                "previous_count": previous_global,
                "proposed_count": proposed_global,
                "min_retain_ratio": args.min_retain_ratio,
            }
            print(f"      global.* 保留上一轮: {previous_global}（原因: {global_reason}，本轮候选 {proposed_global}）")
        else:
            global_nodes_to_write = [] if global_action == "empty" else global_nodes
            global_extra_from_cn_block = sum(
                1 for n in global_nodes_to_write if n.fingerprint() in cn_block_retry_success_fps
            )
            _w0 = time.time()
            n_global = write_outputs(global_nodes_to_write, args.output_dir, prefix="global", repo_path=args.repo, branch=args.branch)
            # P0: 分块输出 (global)
            write_chunked_outputs(global_nodes_to_write, args.output_dir, prefix="global",
                                 repo_path=args.repo, branch=args.branch, chunk_size=100, flag_map=flag_map)
            # P1: 协议分文件输出 (global)
            write_protocol_outputs(global_nodes_to_write, args.output_dir, prefix="global",
                                  repo_path=args.repo, branch=args.branch, flag_map=flag_map)
            # 按地区分文件（基于 global，覆盖面更大）
            write_region_outputs(global_nodes_to_write, args.output_dir)
            output_guard["global"] = {"preserved": False, "previous_count": previous_global, "proposed_count": n_global}
            if global_reason:
                output_guard["global"]["reason"] = global_reason
    else:
        n_global = 0
    # 同时生成全量备份(未测速,供客户端再测)
    # all.* = dedup 后完整池(不含质量过滤/TCP/测速),客户端可全测
    all_valid = apply_flag_prefixes(dedup_pool, flag_map)
    _w0 = time.time()
    n_all = write_outputs(
        all_valid,
        args.output_dir,
        prefix="all",
        repo_path=args.repo,
        flag_map=flag_map,
        branch=getattr(args, "data_branch", "data"),  # all.* 发布在 data 分支（转换链接指向那里）
        mode=args.all_output_mode,
    )
    stage_durations["generate"] = round(time.time() - stage_start, 1)

    elapsed = time.time() - t0
    print("\n┌─────────────────────────────────────────────┐")
    print(f"│  ✅ 完成 [{elapsed:.1f}s]                       ")
    print(f"│  • 原始节点:  {total_raw:>6}")
    print(f"│  • 去重后:    {len(set(nd.fingerprint() for nd in all_nodes)):>6}")
    print(f"│  • TCP 可达:  {len(nodes):>6}")
    print(f"│  • 探活通过:  {nodes_after_probe:>6}")
    print(f"│  • 真实可用:  {real_ok_count:>6}")
    print(f"│  • 国内可达:  {china_reachable_count:>6}")
    print(f"│  • Verified:  {n_top:>6}")
    if args.global_output:
        print(f"│  • Global:    {n_global:>6}")
    print("└─────────────────────────────────────────────┘")

    # 统计 JSON
    proto_pass: dict[str, dict[str, int]] = {}
    for r in results if args.real_test else []:
        t = r.node.type
        if t not in proto_pass:
            proto_pass[t] = {"pass": 0, "fail": 0}
        proto_pass[t]["pass" if r.success else "fail"] += 1

    # per-source 通过率统计
    src_pass: dict[str, dict[str, int]] = {}
    for r in results if args.real_test else []:
        src_name = node_source_map.get(r.node.fingerprint(), "unknown")
        if src_name not in src_pass:
            src_pass[src_name] = {"pass": 0, "fail": 0}
        src_pass[src_name]["pass" if r.success else "fail"] += 1
    source_scores = build_source_scores(
        source_nodes,
        src_pass,
        source_dead_counts,
        source_digests=current_digests,
        source_fetch_errors=source_fetch_errors,
        source_observed_at=source_observed_at,
    )

    stats = {
        "version": __version__,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),  # UTC（CI 运行环境本来就是 UTC，本地运行也统一）
        "duration_sec": round(elapsed, 1),
        "degraded_mode": degraded_mode,
        "stage_durations": stage_durations,
        "sources_total": len(enabled_sources),
        "sources_disabled": len(sources) - len(enabled_sources),
        "sources_healthy": healthy,
        "nodes_raw": total_raw,
        "nodes_dedup": len(set(nd.fingerprint() for nd in all_nodes)),
        "nodes_tcp_ok": nodes_before_probe,
        "nodes_tcp_reachable": nodes_tcp_reachable if args.tcp_check else len(nodes),
        "nodes_probe_ok": nodes_after_probe,
        "nodes_real_ok": real_ok_count,
        "nodes_china_reachable": china_reachable_count,
        "nodes_china_unreachable": china_unreachable_count,
        "nodes_china_unknown": china_unknown_count,
        "nodes_china_cache_hits": china_cache_hits,
        "nodes_plaintext_dropped": plaintext_dropped,
        "probe_error_details": probe_error_top if (args.lightweight_probe and args.real_test) else [],
        "nodes_verified_output": n_top,
        "nodes_global_output": n_global,
        "output_guard": output_guard,
        "nodes_global_extra_from_cn_block": global_extra_from_cn_block,
        "global_skip_target_kinds": ["cn-block"] if args.global_output else [],
        "nodes_all_output": n_all,
        "all_output_mode": args.all_output_mode,
        "protocol_dist": proto_count,
        "filter_rule_hits": filter_rule_hits,
        "protocol_pass_rate": proto_pass,
        "source_pass_rate": src_pass,
        "source_nodes": source_nodes,
        "source_scores": source_scores,
        "tcp_errors": tcp_errors,
        "real_test_errors": real_test_errors,
        "real_test_error_details": real_test_error_details,
        "real_test_error_structured": real_test_error_structured,
        "top_latencies_ms": [round(lat, 1) for _, lat, _ in top if lat > 0][:20],
        "top_jitters_ms": [round(jit, 1) for _, _, jit in top if jit > 0][:20],
        "scoring": {
            "weights": scoring_config.weights,
            "excellent_latency_ms": scoring_config.excellent_latency_ms,
            "bad_latency_ms": scoring_config.bad_latency_ms,
            "bad_jitter_ms": scoring_config.bad_jitter_ms,
            "excellent_tcp_latency_ms": scoring_config.excellent_tcp_latency_ms,
            "bad_tcp_latency_ms": scoring_config.bad_tcp_latency_ms,
            "missing_tcp_score": scoring_config.missing_tcp_score,
            "missing_history_score": scoring_config.missing_history_score,
        },
        "top_scores": [
            {
                "tag": n.tag,
                "server": n.server,
                "type": n.type,
                "source": source,
                "latency_ms": round(lat, 1),
                "jitter_ms": round(jit, 1),
                "score": score,
                "score_breakdown": breakdown,
                "stability_bonus": stability_bonus,
                "speed_kbps": getattr(r, "speed_kbps", 0) if r else 0,
                "fingerprint_resistance": getattr(r, "fingerprint_resistance", "") if r else "",
                "netflix": getattr(r, "netflix_ok", False) if r else False,
                "chatgpt": getattr(r, "chatgpt_ok", False) if r else False,
            }
            for n, lat, jit, score, source, breakdown, r, stability_bonus in scored_valid[:20]
        ],
    }
    os.makedirs(args.output_dir, exist_ok=True)
    write_stats_json(args.output_dir, stats)
    update_trend_history(args.output_dir, stats)

    # Node stability tracking
    if args.real_test and results:
        passed_fps = [r.node.fingerprint() for r in results if r.success]
        failed_fps = [r.node.fingerprint() for r in results if not r.success]
        stability = update_node_stability(args.output_dir, passed_fps, failed_fps,
                                          stats.get("timestamp", ""))
        stats["node_stability_count"] = stability.get("total_tracked", 0) if isinstance(stability, dict) else 0
        # Re-write stats with stability count
        write_stats_json(args.output_dir, stats)
    report_path = write_health_report(args.output_dir, stats)
    print(f"      健康报告: {report_path}")
    readme_path = getattr(args, "readme_path", "README.md")
    if readme_path and update_readme_stats(readme_path, stats):
        print("      README 状态区已更新")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser()
    p.add_argument("--sources", default="config/sources.yaml")
    p.add_argument("--output-dir", default="output")
    p.add_argument("--singbox", default="./sing-box")
    p.add_argument("--top-n", type=int, default=100, help="最终输出的节点数")

    p.add_argument("--fetch-concurrency", type=int, default=30)
    p.add_argument("--fetch-timeout", type=int, default=15)
    p.add_argument("--fetch-overall-timeout", type=int, default=120,
                   help="整批订阅抓取总超时秒数，超时后返回已完成源的部分结果")

    p.add_argument("--tcp-check", action=argparse.BooleanOptionalAction, default=True)
    p.add_argument("--tcp-concurrency", type=int, default=500)
    p.add_argument("--tcp-timeout", type=float, default=2.0)
    p.add_argument("--data-branch", default="data",
                   help="all.* 等大文件发布的分支（CI 每轮强推单提交）")
    p.add_argument("--china-check-max", type=int, default=200,
                   help="国内检查单轮最多测多少个节点（GlobalPing 匿名额度 250 次/小时/IP）")
    p.add_argument("--china-check", action=argparse.BooleanOptionalAction, default=True,
                   help="用 GlobalPing 国内探针验证节点 TCP 可达性（补海外 CI 视角缺失）")

    p.add_argument("--real-test", action=argparse.BooleanOptionalAction, default=True)
    p.add_argument("--test-concurrency", type=int, default=75)
    p.add_argument("--lightweight-probe", action=argparse.BooleanOptionalAction, default=True)
    p.add_argument("--probe-concurrency", type=int, default=100)
    p.add_argument("--probe-timeout", type=float, default=4.0)
    p.add_argument("--probe-startup-wait", type=float, default=0.4)
    p.add_argument("--test-timeout", type=float, default=6.0)
    p.add_argument("--startup-wait", type=float, default=0.6)
    p.add_argument("--test-limit", type=int, default=3000, help="送入真实测试的最大节点数(0=不限)")
    p.add_argument("--quality-filter", action=argparse.BooleanOptionalAction, default=True,
                   help="启用质量预过滤（配置规则 + 同 server/type 降噪）")
    p.add_argument("--filter-rules", default="config/filter_rules.yaml",
                   help="质量过滤规则配置文件；不存在时使用保守默认规则")
    p.add_argument("--scoring-rules", default="config/scoring.yaml",
                   help="节点评分权重配置文件；不存在时使用内置默认权重")
    p.add_argument("--max-per-server", type=int, default=0,
                   help="§2.2 同 server IP 最多保留的节点数 (0=不限, 默认; 1/2=严格, 但可能误杀 AWS/Hetzner 上不同用户的节点)")
    p.add_argument("--min-latency", type=float, default=30.0,
                   help="真实测试最低延迟阈值(ms)，低于此值视为可疑；设为 0 可关闭")
    p.add_argument("--global-output", action=argparse.BooleanOptionalAction, default=True,
                   help="额外生成 global.*：严格 verified + 仅跳过 cn-block 复测通过的节点")
    p.add_argument("--min-retain-ratio", type=float, default=0.5,
                   help="verified/global 本轮数量低于上一轮该比例时保留上一轮输出；设为 0 可关闭（默认 0.5）")
    p.add_argument("--all-output-mode", choices=("full", "light"), default=os.environ.get("AUTONODES_ALL_OUTPUT_MODE", "full"),
                   help="all.* 输出模式: full=全格式兼容旧 URL; light=只保留 txt/urls/converter, 降低大文件成本")
    p.add_argument("--repo", default="LeilaoMi/AutoMergePublicNodes-Optimized",
                   help="用于生成 jsDelivr 订阅转换链接的 owner/repo")
    p.add_argument("--branch", default=os.environ.get("AUTONODES_BRANCH", "main"),
                   help="用于生成 jsDelivr 订阅转换链接的分支名 (默认 main; CI 传入 ${{ github.event.repository.default_branch }})")
    return p


def main():
    p = build_parser()
    args = p.parse_args()

    # 参数验证
    if args.top_n < 0:
        p.error("--top-n 必须 >= 0")
    if args.fetch_concurrency <= 0:
        p.error("--fetch-concurrency 必须 > 0")
    if args.fetch_overall_timeout <= 0:
        p.error("--fetch-overall-timeout 必须 > 0")
    if args.tcp_concurrency <= 0:
        p.error("--tcp-concurrency 必须 > 0")
    if args.test_concurrency <= 0:
        p.error("--test-concurrency 必须 > 0")
    if args.test_limit < 0:
        p.error("--test-limit 必须 >= 0")
    if args.min_latency < 0:
        p.error("--min-latency 必须 >= 0")
    if args.min_retain_ratio < 0:
        p.error("--min-retain-ratio 必须 >= 0")

    # 环境变量覆盖（CI 或容器场景常用）
    if os.environ.get("AUTONODES_TOP_N"):
        args.top_n = int(os.environ["AUTONODES_TOP_N"])
    if os.environ.get("AUTONODES_TEST_LIMIT"):
        args.test_limit = int(os.environ["AUTONODES_TEST_LIMIT"])
    asyncio.run(run(args))


if __name__ == "__main__":
    main()
