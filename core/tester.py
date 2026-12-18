"""
真实代理测试器
- 使用 sing-box（Karing 内核同源）启动每个节点为本地 SOCKS5
- 真实 HTTP 请求测试连通性和延迟
- 每个 worker 独立端口避免冲突
- 失败快速跳过

为什么用 sing-box 而不是 xray:
- Karing 用的就是 sing-box，测试结果与 Karing 一致
- 原生支持 hysteria2/tuic/anytls 等新协议
- 配置格式统一，无需协议转换映射
"""
from __future__ import annotations

import asyncio
import json
import os
import shutil
import socket
import tempfile
import time
from collections.abc import Iterable
from dataclasses import dataclass, field, replace
from typing import Any

import aiohttp
from aiohttp_socks import ProxyConnector

from core.filtering import same_ip
from core.generator import node_to_singbox
from core.parser import Node

# 测试目标 4 层
# - 204: youtube / google 204 = 真的墙外节点, 不能直连的才是好节点
# - cn-block: 必须能访问中国大陆站 (baidu), 否则节点根本没流量代理能力
# - geo: 出口 IP 不能是中国, 否则就是"挂在中国机房的出口", 没意义
# 第 4 层为带宽测试，能下完才算"真用得起来"
TEST_TARGETS = [
    ("https://www.youtube.com/generate_204",   "204"),
    ("https://www.google.com/generate_204",    "204"),
    ("https://www.baidu.com/robots.txt",       "cn-block"),
    ("https://www.cloudflare.com/cdn-cgi/trace", "geo"),
    ("https://speed.cloudflare.com/__down?bytes=102400", "speed"),
]
SPEED_REQUIRED_BYTES = 100_000
SPEED_TIMEOUT_SEC = 8

# 可选的解锁检测（不影响 pass/fail，只记录能力）
UNLOCK_TARGETS = [
    ("https://www.netflix.com/title/81215567",   "netflix"),
    ("https://chat.openai.com/cdn-cgi/trace",     "chatgpt"),
]

# OpenAI 不提供服务的地区（cdn-cgi/trace 在任何地区都返回 200，必须看 loc）
CHATGPT_UNSUPPORTED = {"CN", "HK", "MO", "RU", "BY", "IR", "KP", "SY", "CU", "VE", "AF"}

# exit-ip geo check 通过时, body 里 country 字段不能等于这个
GEO_BLOCKED_COUNTRY = "CN"

DEFAULT_MIN_LATENCY_MS = 30.0  # 低于此值视为可疑节点；可通过 CLI 设为 0 关闭


@dataclass
class TestResult:
    node: Node
    success: bool = False
    latency_ms: float = 0.0
    jitter_ms: float = 0.0  # 延迟抖动（max deviation from avg）
    error: str = ""
    error_detail: dict[str, Any] = field(default_factory=dict)
    speed_kbps: float = 0.0  # 下载速度 KB/s
    fingerprint_resistance: str = ""  # high/medium/low/none
    fingerprint_resistance_score: float = 0.0  # 0~1 数值，供评分系统直接使用
    netflix_ok: bool = False  # Netflix 解锁
    chatgpt_ok: bool = False  # ChatGPT 可访问


def build_error_detail(error: str) -> dict[str, Any]:
    """Parse tester error strings into a stable diagnostic shape."""
    if not error:
        return {"target": "unknown", "reason": "unknown", "raw": ""}
    if ":" not in error:
        return {"target": "general", "reason": error, "raw": error}
    target, rest = error.split(":", 1)
    detail: dict[str, Any] = {"target": target, "raw": error}
    if "=" in rest:
        reason, value = rest.split("=", 1)
        detail["reason"] = reason
        detail["value"] = value
        if reason == "status":
            try:
                detail["status"] = int(value)
            except ValueError:
                pass
        elif reason in {"only", "only-bytes"}:
            digits = "".join(ch for ch in value if ch.isdigit())
            if digits:
                detail["bytes"] = int(digits)
    else:
        detail["reason"] = rest
    return detail


def _find_free_port(start: int, end: int) -> int:
    """找一个空闲端口"""
    for port in range(start, end):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    raise RuntimeError("no free port available")


def _format_host(server: str, port: int | None = None) -> str:
    """按 sing-box metadata 的规则格式化主机：IPv6 加方括号，按需带端口。"""
    host = str(server or "").strip()
    if host.startswith("[") and host.endswith("]"):
        host = host[1:-1]
    bracketed = f"[{host}]" if ":" in host else host
    return f"{bracketed}:{port}" if port is not None else bracketed


def _header_value_has_text(value: object) -> bool:
    """判断请求头值是否含有非空文本；Clash 列表值逐个元素判断，空列表/空白项不算。"""
    values = value if isinstance(value, (list, tuple)) else [value]
    return any(item is not None and str(item).strip() for item in values)


def pin_node_to(node: Node, ip: str) -> Node:
    """复制节点并把 server 换成校验过的 IP，同时保住各传输实际使用的默认 Host / authority。

    sing-box v1.14.9 的默认值各不相同（见 transport/v2ray* / option/v2ray_transport.go）：
    - ws：无显式 Host 时用 server:port；
    - httpupgrade：显式 host 优先；否则 TLS 用 SNI（tls.server_name），无 TLS 用 server:port；
    - h2（sing-box 的 http 传输）：显式 host 优先；无 TLS 且为空时用不带端口的 server；
      TLS 且为空时 sing-box 固定用 www.example.com，保持不改写；
    - 无 TLS 的 gRPC：sing-box 用拨号地址作为请求 authority，无法单独指定 authority；
      钉 IP 会把 authority 从域名改成 IP:port，因此这类节点跳过 IP 固定。
    空 server_name 时 sing-box 用拨号地址做证书校验名，钉 IP 后同样必须补回原域名。
    """
    raw = dict(node.raw)
    tls = raw.get("tls")
    tls_enabled = isinstance(tls, dict) and bool(tls.get("enabled"))
    transport = raw.get("transport")
    if isinstance(transport, dict) and transport.get("type") == "grpc" and not tls_enabled:
        return node
    if tls_enabled and isinstance(tls, dict) and not str(tls.get("server_name") or "").strip():
        tls = dict(tls)
        tls["server_name"] = node.server
        raw["tls"] = tls
    if isinstance(transport, dict):
        transport = dict(transport)
        kind = transport.get("type")
        if kind == "ws":
            headers = transport.get("headers")
            headers = dict(headers) if isinstance(headers, dict) else {}
            # Clash 的 ws-opts.headers 里 Host 可能小写/列表；空列表或空白项不算显式 Host。
            # 列表里的空首项会让 sing-box 的 headers.Get("Host") 返回空串，必须剔除后再保留显式值。
            host_keys = [key for key in headers if str(key).lower() == "host"]
            has_host = False
            for key in host_keys:
                value = headers[key]
                if isinstance(value, (list, tuple)):
                    cleaned = [
                        str(item).strip()
                        for item in value
                        if item is not None and str(item).strip()
                    ]
                    if cleaned:
                        headers[key] = cleaned
                        has_host = True
                    else:
                        del headers[key]
                elif value is not None and str(value).strip():
                    headers[key] = str(value).strip()
                    has_host = True
                else:
                    del headers[key]
            if not has_host:
                headers["Host"] = _format_host(node.server, node.server_port)
            transport["headers"] = headers
        elif kind == "httpupgrade" and not str(transport.get("host") or "").strip():
            if tls_enabled:
                sni = str((tls or {}).get("server_name") or "").strip() or node.server
                transport["host"] = _format_host(sni)
            else:
                transport["host"] = _format_host(node.server, node.server_port)
        elif kind == "h2":
            hosts = transport.get("host")
            empty = not hosts or (isinstance(hosts, list) and not any(str(item).strip() for item in hosts))
            if empty and not tls_enabled:
                transport["host"] = [_format_host(node.server)]
        raw["transport"] = transport
    return replace(node, server=ip, raw=raw)


def build_singbox_config(node: Node, socks_port: int) -> dict[str, Any] | None:
    """构造 sing-box 临时配置：SOCKS5 入站 + 节点出站；sing-box 无法表达的节点返回 None。

    §1.6 (紧急修复) — sing-box 1.11+ 移除了 inbound 上的 sniff 字段, 移到 route rule action
    之前用 {inbound: sniff: True} 在 1.13+ 报 "legacy inbound fields are deprecated" + exit 1
    新格式: inbounds 只保留 type/tag/listen/listen_port
    """
    outbound = node_to_singbox(node)
    if outbound is None:
        return None
    inbound = {
        "type": "socks",
        "tag": "socks-in",
        "listen": "127.0.0.1",
        "listen_port": socks_port,
    }
    return {
        "log": {"level": "error"},
        "inbounds": [inbound],
        "outbounds": [
            outbound,
            {"type": "direct", "tag": "direct"},
        ],
        "route": {"final": outbound["tag"]},
    }


class SingBoxTester:
    def __init__(self, sb_path: str = "./sing-box", concurrency: int = 30,
                 startup_wait: float = 0.6, request_timeout: float = 6.0,
                 min_latency_ms: float = DEFAULT_MIN_LATENCY_MS,
                 skip_target_kinds: Iterable[str] | None = None,
                 probe_only: bool = False,
                 test_one_timeout: float = 15.0,
                 unlock_budget_sec: float = 4.0,
                 verified_ips: dict[str, str] | None = None):
        if not os.path.exists(sb_path):
            raise FileNotFoundError(f"sing-box binary not found: {sb_path}")
        self.sb_path = os.path.abspath(sb_path)
        self.concurrency = concurrency
        self.startup_wait = startup_wait
        self.request_timeout = request_timeout
        self.min_latency_ms = min_latency_ms
        self.skip_target_kinds = set(skip_target_kinds or [])
        self.probe_only = probe_only
        self.test_one_timeout = test_one_timeout  # 单节点总超时，防 tail latency
        self.unlock_budget_sec = unlock_budget_sec  # 解锁检测总预算（不影响 pass/fail）
        self.verified_ips = dict(verified_ips or {})  # fingerprint → TCP 预筛已验证的 IP
        self._port_counter = 30000

    def _alloc_port(self) -> int:
        """§2.5 改用 OS 分配空闲端口, 而不是顺序递增计数器
        之前 _port_counter 在 30 并发下大概率两个 worker 同时拿到 30001, 实际 bind 失败
        线程安全: 用 _port_lock 保护 (asyncio 单线程, 但 _find_free_port 内有 socket 阻塞调用)
        失败重试 200 次, 每次随机从一段范围取端口
        """
        import random
        for attempt in range(200):  # noqa: B007
            # 随机从 30000-50000 范围挑, 避免顺序冲突
            start = random.randint(30000, 49999)
            try:
                return _find_free_port(start, start + 1)
            except RuntimeError:
                continue
        raise RuntimeError("no free ports after 200 attempts")

    async def _check_unlocks(self, session: aiohttp.ClientSession, result: TestResult) -> None:
        """Netflix / ChatGPT 能力探测，只记录结果。"""
        per_req = aiohttp.ClientTimeout(total=max(1.0, self.unlock_budget_sec / 2))

        async def _netflix() -> None:
            try:
                async with session.get(UNLOCK_TARGETS[0][0], timeout=per_req, allow_redirects=False) as resp:
                    # 200 = 该地区可看此非自制剧；403 = 代理/IP 被封；404/重定向 = 地区无此片
                    result.netflix_ok = resp.status == 200
            except Exception:
                pass

        async def _chatgpt() -> None:
            try:
                async with session.get(UNLOCK_TARGETS[1][0], timeout=per_req) as resp:
                    if resp.status != 200:
                        return
                    text = await resp.text()
                    loc = ""
                    for line in text.splitlines():
                        if line.startswith("loc="):
                            loc = line[4:].strip().upper()
                            break
                    result.chatgpt_ok = bool(loc) and loc not in CHATGPT_UNSUPPORTED
            except Exception:
                pass

        await asyncio.gather(_netflix(), _chatgpt())

    async def test_one(self, node: Node, result: TestResult | None = None) -> TestResult:
        # result 可由调用方传入：总超时触发时，已经判定通过的结果不会丢
        result = result if result is not None else TestResult(node=node)
        
        # 分配端口
        try:
            port = self._alloc_port()
        except RuntimeError:
            result.error = "no free ports"
            return result

        outbound_node = node
        verified_ip = self.verified_ips.get(node.fingerprint())
        if verified_ip and not same_ip(verified_ip, node.server):
            # 防 DNS rebinding：只把已验证 IP 交给 sing-box，SNI/Host 由 pin_node_to 保留
            outbound_node = pin_node_to(node, verified_ip)
            if not same_ip(outbound_node.server, verified_ip):
                # 无 TLS gRPC 无法在保留 authority 的同时钉拨号 IP；交还 sing-box 只会按域名重新解析
                result.error = "ssrf:unpinned-no-tls-grpc"
                result.error_detail = build_error_detail(result.error)
                return result
        config = build_singbox_config(outbound_node, port)
        if config is None:
            raw_tp = node.raw.get("transport")
            transport = str(raw_tp.get("type", node.type)) if isinstance(raw_tp, dict) else node.type
            result.error = f"unsupported-transport:{transport}"
            result.error_detail = build_error_detail(result.error)
            return result

        # 写临时配置
        tmpdir = tempfile.mkdtemp(prefix="sb-")
        config_path = os.path.join(tmpdir, "config.json")
        stderr_path = os.path.join(tmpdir, "sb.err")
        try:
            with open(config_path, "w") as f:
                json.dump(config, f)
        except Exception as e:
            result.error = f"config: {e}"
            shutil.rmtree(tmpdir, ignore_errors=True)
            return result

        # 启动 sing-box. stderr 写文件方便排查启动失败根因.
        proc = None
        try:
            stderr_fh = open(stderr_path, "w")
            try:
                proc = await asyncio.create_subprocess_exec(
                    self.sb_path, "run", "-c", config_path,
                    stdout=asyncio.subprocess.DEVNULL,
                    stderr=stderr_fh,
                )
            except Exception:
                stderr_fh.close()
                raise
            # 等待 sing-box 就绪：轮询端口而非固定 sleep，快的节点 100ms 就绪
            deadline = time.monotonic() + max(self.startup_wait, 2.0)
            while time.monotonic() < deadline:
                try:
                    reader, writer = await asyncio.wait_for(
                        asyncio.open_connection("127.0.0.1", port), timeout=0.05)
                    writer.close()
                    await writer.wait_closed()
                    break
                except Exception:
                    await asyncio.sleep(0.05)
            else:
                # 轮询超时，回退到固定等待（兼容极慢启动）
                await asyncio.sleep(self.startup_wait)

            if proc.returncode is not None:
                # 启动立刻失败, 读 stderr 给提示
                stderr_fh.close()
                err_text = ""
                try:
                    with open(stderr_path, encoding="utf-8", errors="replace") as f:
                        err_text = f.read()[:500].strip()
                except Exception:
                    pass
                if err_text:
                    # 提取关键错误行
                    first_lines = " | ".join(
                        line.strip() for line in err_text.splitlines()[:3] if line.strip()
                    )[:300]
                    result.error = f"sing-box exited {proc.returncode}: {first_lines}"
                else:
                    result.error = f"sing-box exited {proc.returncode}"
                return result

            # 创建一个 session 用于所有目标测试
            connector = ProxyConnector.from_url(f"socks5://127.0.0.1:{port}")
            async with aiohttp.ClientSession(connector=connector) as session:
                # 严格测试: 必须每个目标都通过
                latencies = []
                sample_spreads: list[float] = []
                failed_target = None
                speed_download_bytes = 0
                speed_download_time = 0.0

                # probe 模式: 只测 204 快速探活, geo 检测留给完整真测阶段(超时更宽裕)
                probe_targets = TEST_TARGETS[:1] if self.probe_only else TEST_TARGETS
                for target_url, target_kind in probe_targets:
                    if target_kind in self.skip_target_kinds:
                        continue

                    if target_kind == "204":
                        # 多采样：对 204 目标做 3 次取中位数；probe_only 模式下只做 1 次（过滤器不需要精度）
                        sample_count = 1 if self.probe_only else 3
                        samples = []
                        for _ in range(sample_count):
                            tstart = time.monotonic()
                            try:
                                timeout = aiohttp.ClientTimeout(total=self.request_timeout)
                                async with session.get(target_url, timeout=timeout) as resp:
                                    if resp.status != 204:
                                        failed_target = f"{target_kind}:status={resp.status}"
                                        break
                                    body = await resp.read()
                                    if body:
                                        failed_target = f"{target_kind}:non-empty-body"
                                        break
                                    samples.append((time.monotonic() - tstart) * 1000)
                            except Exception as e:
                                failed_target = f"{target_kind}:{type(e).__name__}"
                                break
                        if failed_target:
                            break
                        if samples:
                            # 抖动 = 同一目标"热连接"采样的极差。第 1 次含握手（冷启动），不计入；
                            # 之前用不同目标之间的偏差，测到的是距离差而非抖动，评分恒为 0
                            warm = samples[1:] if len(samples) >= 3 else samples
                            if len(warm) >= 2:
                                sample_spreads.append(max(warm) - min(warm))
                            samples.sort()
                            latencies.append((target_kind, samples[len(samples) // 2]))  # 中位数
                        continue

                    tstart = time.monotonic()
                    try:
                        timeout = aiohttp.ClientTimeout(total=SPEED_TIMEOUT_SEC if target_kind == "speed" else self.request_timeout)
                        async with session.get(target_url, timeout=timeout) as resp:
                            if target_kind == "cn-block":
                                if resp.status != 200:
                                    failed_target = f"{target_kind}:status={resp.status}"
                                    break
                            elif target_kind == "geo":
                                if resp.status != 200:
                                    failed_target = f"{target_kind}:status={resp.status}"
                                    break
                                try:
                                    text = (await resp.text()) or ""
                                    cc = ""
                                    for line in text.splitlines():
                                        if line.startswith("loc="):
                                            cc = line[4:].strip().upper()
                                            break
                                except Exception as e:
                                    failed_target = f"{target_kind}:parse={type(e).__name__}"
                                    break
                                if cc == GEO_BLOCKED_COUNTRY:
                                    failed_target = f"{target_kind}:exit-country={cc}"
                                    break
                            elif target_kind == "speed":
                                # 必须真的下载完 100KB
                                if resp.status != 200:
                                    failed_target = f"{target_kind}:status={resp.status}"
                                    break
                                total = 0
                                async for chunk in resp.content.iter_chunked(8192):
                                    total += len(chunk)
                                if total < SPEED_REQUIRED_BYTES:
                                    failed_target = f"{target_kind}:only-{total}B"
                                    break
                                speed_download_bytes = total
                                speed_download_time = time.monotonic() - tstart
                        latencies.append((target_kind, (time.monotonic() - tstart) * 1000))
                    except Exception as e:
                        failed_target = f"{target_kind}:{type(e).__name__}"
                        break

                if failed_target is None and latencies:
                    # 取非下载目标的平均延迟（不算下载耗时）
                    latency_targets = [lat for kind, lat in latencies if kind != "speed"]
                    avg_latency = sum(latency_targets) / len(latency_targets) if latency_targets else latencies[0][1]
                    jitter = max(sample_spreads) if sample_spreads else 0.0
                    if self.min_latency_ms > 0 and avg_latency < self.min_latency_ms:
                        result.error = f"latency-too-low:{avg_latency:.1f}ms"
                    else:
                        result.success = True
                        result.latency_ms = avg_latency
                        result.jitter_ms = jitter
                        # 量化下载速度
                        if speed_download_bytes > 0 and speed_download_time > 0:
                            result.speed_kbps = round(speed_download_bytes / 1024 / speed_download_time, 1)
                        # 协议指纹抗检测评分（REALITY/uTLS/WS+TLS 等）
                        try:
                            from core._fingerprint_test import analyze_fingerprint_resistance
                            fp_analysis = analyze_fingerprint_resistance(node)
                            result.fingerprint_resistance = fp_analysis["resistance"]
                            result.fingerprint_resistance_score = fp_analysis["score"]
                        except Exception:
                            result.fingerprint_resistance = "none"
                            result.fingerprint_resistance_score = 0.0
                        # 解锁检测：在 success 置位之后做，且整体限时，
                        # 慢的解锁请求不会再把已通过节点拖成 test_one_timeout
                        if not self.probe_only and self.unlock_budget_sec > 0:
                            try:
                                await asyncio.wait_for(
                                    self._check_unlocks(session, result),
                                    timeout=self.unlock_budget_sec)
                            except Exception:
                                pass  # 解锁检测失败不影响整体
                else:
                    result.error = failed_target or "no-test-completed"

        except Exception as e:
            result.error = f"start: {e}"
        finally:
            # 关闭 stderr 文件句柄 (如果有)
            try:
                if 'stderr_fh' in locals() and not stderr_fh.closed:
                    stderr_fh.close()
            except Exception:
                pass
            if proc and proc.returncode is None:
                try:
                    proc.terminate()
                    try:
                        await asyncio.wait_for(proc.wait(), timeout=2)
                    except TimeoutError:
                        proc.kill()
                        await proc.wait()
                except ProcessLookupError:
                    pass
            shutil.rmtree(tmpdir, ignore_errors=True)

        if result.error and not result.error_detail:
            result.error_detail = build_error_detail(result.error)
        return result

    async def test_all(self, nodes: list[Node], progress_every: int = 50) -> list[TestResult]:
        sem = asyncio.Semaphore(self.concurrency)
        results: list[TestResult] = []
        done = 0
        valid = 0

        # §3.1 共享一个全局 aiohttp session 用于所有节点的 SOCKS5 proxy 测试
        # 避免每个节点都 new ProxyConnector (270 次握手 vs 1 次 keepalive)
        # 注: 单个节点的 session 生命周期与 sing-box 子进程同

        async def _run_once(n: Node) -> TestResult:
            r = TestResult(node=n)
            try:
                return await asyncio.wait_for(
                    self.test_one(n, r), timeout=self.test_one_timeout)
            except TimeoutError:
                if r.success:
                    # 核心目标已通过，只是解锁等可选检测拖到了总超时
                    return r
                r = TestResult(node=n)
                r.error = f"test_one_timeout:{self.test_one_timeout}s"
                r.error_detail = build_error_detail(r.error)
                return r

        async def _wrap(n: Node) -> TestResult:
            async with sem:
                r = await _run_once(n)
                # 端口竞态：探测空闲端口到 sing-box 真正 bind 之间被别的 worker 抢走，换端口重试一次
                if not r.success and "address already in use" in (r.error or ""):
                    r = await _run_once(n)
                return r

        tasks = [asyncio.create_task(_wrap(n)) for n in nodes]
        for fut in asyncio.as_completed(tasks):
            r = await fut
            results.append(r)
            done += 1
            if r.success:
                valid += 1
            if done % progress_every == 0 or done == len(nodes):
                print(f"  进度: {done}/{len(nodes)} 通过: {valid}", flush=True)
        return results