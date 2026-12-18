"""
订阅源抓取器
- 异步并发抓取
- 支持动态 URL (日期模板 %Y/%m/%d)
- 支持订阅列表 (一个 URL 中含多个 URL)
- 自动 base64 解码
- 重试机制
"""
from __future__ import annotations

import asyncio
import datetime
import logging
import re
import socket
from dataclasses import dataclass, field
from urllib.parse import urljoin, urlsplit

logger = logging.getLogger(__name__)

import aiohttp
import yaml
from aiohttp.abc import AbstractResolver, ResolveResult
from yarl import URL as YarlURL

from core.filtering import is_ssrf_target
from core.parser import Node, parse_content


@dataclass
class Source:
    url: str
    name: str = ""                # 来源名称
    kind: str = "url"             # url | dynamic | list
    enabled: bool = True
    ignore_protocols: set[str] = field(default_factory=set)
    max_nodes: int = 0            # 0 表示不限

    @property
    def resolved_url(self) -> str:
        """处理动态 URL（日期模板）

        只有 kind="dynamic" 的源把 URL 当模板；其余源的 % 是百分号编码，必须原样保留。
        """
        if self.kind != "dynamic" or "%" not in self.url:
            return self.url
        now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
        # strftime 会把 %20（宽度 20）、%B、%E4 当日期指令吃掉，a%20b 会变成 20 宽的 "Dec" 填充。
        # 编码的规范形式是大写十六进制，先把它们的 % 写成 %%，strftime 再原样还原；
        # 小写十六进制（%e4）和 %e、%d 这类指令撞车，仍按指令处理，%d01 也照旧展开。
        protected = PERCENT_ESCAPE_RE.sub(lambda m: "%" + m.group(0), self.url)
        return now.strftime(protected)


@dataclass
class FetchResult:
    source: Source
    success: bool = False
    nodes: list[Node] = field(default_factory=list)
    error: str = ""
    duration: float = 0.0
    bytes_received: int = 0


# 批次总超时截断未完成源时写入的 error 标记；这不是源自身失败，调用方不得据此推进停用。
OVERALL_TIMEOUT_ERROR = "overall-timeout"


JSDELIVR_RE = re.compile(r"https?://raw\.githubusercontent\.com/([^/]+)/([^/]+)/(?:refs/heads/)?([^/]+)/(.+)")

# 百分号编码的规范形式是大写十六进制（RFC 3986 §6.2.2.1）：%20、%2F、%E4%B8%AD。
# 小写十六进制（%e4）与 %e、%d 这类日期指令写法重叠，不在此列。
PERCENT_ESCAPE_RE = re.compile(r"%[0-9A-F]{2}")

# §2.6 单源最大下载字节数, 超过直接 reject, 防止恶意源喂大文件吃光内存
MAX_FETCH_BYTES = 20 * 1024 * 1024
REDIRECT_STATUSES = frozenset({301, 302, 303, 307, 308})
MAX_REDIRECTS = 5


class SsrfBlockedError(OSError):
    """目标域名解析到私有/回环/链路本地/保留地址时在解析层直接拦截。"""


class SsrfBlockingResolver(AbstractResolver):
    """在真正建连前校验解析结果，消除先 getaddrinfo 再 open_connection 的二次解析窗口。"""

    def __init__(self, inner: AbstractResolver | None = None) -> None:
        self._inner = inner if inner is not None else aiohttp.ThreadedResolver()

    async def resolve(self, host: str, port: int = 0, family: socket.AddressFamily = socket.AF_INET) -> list[ResolveResult]:
        results = await self._inner.resolve(host, port, family)
        for item in results:
            ip = str(item.get("host", ""))
            if is_ssrf_target(ip):
                raise SsrfBlockedError(f"SSRFBlocked: {host} resolved to private address {ip}")
        return results

    async def close(self) -> None:
        await self._inner.close()


def validate_fetch_url(url: str) -> str | None:
    """校验待抓取/跳转 URL 的协议与主机；返回错误原因，合法返回 None。"""
    try:
        parsed = urlsplit(url)
        _ = parsed.port
        original_host = parsed.hostname
        # yarl 会按 IDNA/NFKC 归一化主机名（如全角句点、全角数字），aiohttp 建连时用的也是这个结果
        host = YarlURL(url).raw_host or ""
    except (ValueError, TypeError):
        return "invalid-url"
    scheme = parsed.scheme.lower()
    if scheme not in ("http", "https"):
        return f"blocked-scheme:{scheme or 'none'}"
    if not host:
        return "missing-host"
    # 非 ASCII 主机名可在归一化后变成内网 IP 或另一个域名，直接拒绝
    if (original_host and not original_host.isascii()) or not host.isascii():
        return f"blocked-host:{original_host or host}"
    normalized = host.rstrip(".").lower()
    if is_ssrf_target(normalized) or normalized == "localhost" or normalized.endswith(".localhost"):
        return f"blocked-host:{original_host or host}"
    return None


def resolve_redirect_target(current_url: str, location: str) -> tuple[str | None, str | None]:
    """解析重定向目标并复验协议与主机；返回 (target, error)。"""
    try:
        target = urljoin(current_url, location.strip())
    except ValueError:
        return None, "invalid-redirect"
    err = validate_fetch_url(target)
    if err:
        return None, f"blocked-redirect:{err}"
    return target, None


def to_jsdelivr(url: str) -> str:
    """将 raw.githubusercontent.com 转 jsdelivr CDN（国内更稳定）"""
    m = JSDELIVR_RE.match(url)
    if not m:
        return url
    user, repo, branch, path = m.groups()
    return f"https://cdn.jsdelivr.net/gh/{user}/{repo}@{branch}/{path}"


async def _fetch_once(session: aiohttp.ClientSession, url: str, timeout: int) -> tuple[str, str, int]:
    """单次抓取（含安全重定向跟进）；返回 (status, 内容/错误, 字节数)，status 为 ok/error/retry。"""
    current_url = url
    for hop in range(MAX_REDIRECTS + 1):
        bad = validate_fetch_url(current_url)
        if bad:
            return "error", bad, 0
        async with session.get(
            current_url,
            timeout=aiohttp.ClientTimeout(total=timeout),
            allow_redirects=False,
        ) as resp:
            if resp.status in REDIRECT_STATUSES:
                location = resp.headers.get("Location")
                if not location:
                    return "error", f"HTTP {resp.status}", 0
                if hop >= MAX_REDIRECTS:
                    return "error", "too-many-redirects", 0
                target, err = resolve_redirect_target(current_url, location)
                if err or target is None:
                    return "error", err or "invalid-redirect", 0
                current_url = target
                continue
            if resp.status != 200:
                if resp.status == 429:
                    return "retry", "HTTP 429", 0
                return "error", f"HTTP {resp.status}", 0
            data = bytearray()
            async for chunk in resp.content.iter_chunked(65536):
                data.extend(chunk)
                if len(data) > MAX_FETCH_BYTES:
                    return "error", f"too-large:>{MAX_FETCH_BYTES}", 0
            try:
                text = data.decode("utf-8", errors="replace")
            except Exception:
                text = ""
            return "ok", text, len(data)
    return "error", "too-many-redirects", 0


async def _fetch_one(session: aiohttp.ClientSession, url: str, timeout: int = 15, retries: int = 2) -> tuple[bool, str, int]:
    """抓取单个 URL，返回 (成功, 内容/错误, 字节数)，带重试"""
    last_err = ""
    for attempt in range(retries + 1):
        try:
            status, content, n_bytes = await _fetch_once(session, url, timeout)
            if status == "ok":
                return True, content, n_bytes
            if status == "retry":
                last_err = content
                if attempt < retries:
                    await asyncio.sleep(1.5 * (attempt + 1))
                    continue
                return False, last_err, 0
            return False, content, 0
        except TimeoutError:
            last_err = "timeout"
            if attempt < retries:
                await asyncio.sleep(0.5 * (attempt + 1))
                continue
            return False, "timeout", 0
        except Exception as e:
            os_err = getattr(e, "os_error", None)
            if isinstance(os_err, SsrfBlockedError):
                return False, str(os_err)[:100], 0
            if "SSRFBlocked" in str(e):
                return False, str(e)[:100], 0
            last_err = str(e)[:100]
            if attempt < retries:
                await asyncio.sleep(0.5 * (attempt + 1))
                continue
            return False, last_err, 0
    return False, last_err, 0


async def fetch_source(session: aiohttp.ClientSession, src: Source, timeout: int = 15) -> FetchResult:
    """抓取单个订阅源"""
    start = asyncio.get_event_loop().time()
    result = FetchResult(source=src)

    url = src.resolved_url

    # 先尝试原始 URL，失败则尝试 jsdelivr CDN
    candidates = [url]
    cdn = to_jsdelivr(url)
    if cdn != url:
        candidates.append(cdn)

    last_err = ""
    text = ""
    for candidate in candidates:
        ok, content, n_bytes = await _fetch_one(session, candidate, timeout, retries=2)
        if ok:
            text = content
            result.bytes_received = n_bytes
            break
        last_err = content

    if not text:
        result.error = last_err
        result.duration = asyncio.get_event_loop().time() - start
        return result

    # 订阅列表：每行是另一个 URL
    if src.kind == "list":
        sub_urls = []
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "://" not in line:
                continue
            err = validate_fetch_url(line)
            if err:
                logger.warning("skip unsafe list url %s: %s", line[:120], err)
                continue
            sub_urls.append(line)
        # 递归抓取（限制深度为 1），并发限制避免 list 源被慢 URL 串行拖垮。
        list_sem = asyncio.Semaphore(10)

        async def _fetch_sub(sub_url: str) -> list[Node]:
            async with list_sem:
                ok, content, _ = await _fetch_one(session, sub_url, timeout)
                return parse_content(content) if ok else []

        sub_results = await asyncio.gather(*[_fetch_sub(u) for u in sub_urls[:50]])
        for sub_nodes in sub_results:
            result.nodes.extend(sub_nodes)
    else:
        result.nodes = parse_content(text)

    # 协议过滤
    if src.ignore_protocols:
        result.nodes = [n for n in result.nodes if n.type not in src.ignore_protocols]

    # 数量限制
    if src.max_nodes > 0 and len(result.nodes) > src.max_nodes:
        result.nodes = result.nodes[:src.max_nodes]

    result.success = True
    result.duration = asyncio.get_event_loop().time() - start
    return result


async def fetch_text_validated(url: str, timeout: int = 15, retries: int = 1) -> tuple[bool, str, int]:
    """抓取单个 URL 文本，复用 SSRF 解析与每一跳重定向校验。

    与 :func:`fetch_all` 共用 :func:`_fetch_once`，因此调用方拿到的是同一套
    协议/主机/重定向/大小上限检查；新源发现工具用它试抓候选源。
    """
    bad = validate_fetch_url(url)
    if bad:
        return False, bad, 0
    connector = aiohttp.TCPConnector(limit=4, resolver=SsrfBlockingResolver())
    headers = {
        "User-Agent": "ClashforWindows/0.20.39 (clash-meta)",
        "Accept": "*/*",
    }
    async with aiohttp.ClientSession(connector=connector, headers=headers) as session:
        return await _fetch_one(session, url, timeout, retries=retries)


async def fetch_all(sources: list[Source], concurrency: int = 30, timeout: int = 15,
                  overall_timeout: int = 120) -> list[FetchResult]:
    """并发抓取所有订阅源

    §3.3 — 加 overall_timeout 防止单源 hang 住整批, 默认 120s 总上限
    """
    sem = asyncio.Semaphore(concurrency)
    connector = aiohttp.TCPConnector(limit=concurrency * 2, resolver=SsrfBlockingResolver())
    headers = {
        "User-Agent": "ClashforWindows/0.20.39 (clash-meta)",
        "Accept": "*/*",
    }

    async def _wrapped(session, src):
        async with sem:
            return await fetch_source(session, src, timeout)

    async with aiohttp.ClientSession(connector=connector, headers=headers) as session:
        task_sources = [(asyncio.create_task(_wrapped(session, s)), s) for s in sources if s.enabled]
        tasks = [task for task, _ in task_sources]
        try:
            return await asyncio.wait_for(asyncio.gather(*tasks), timeout=overall_timeout)
        except TimeoutError:
            logger.warning("fetch_all overall timeout (%ss), returning partial results with timeout records",
                           overall_timeout)
            results: list[FetchResult] = []
            for task, src in task_sources:
                if task.done() and not task.cancelled():
                    exc = task.exception()
                    if exc is None:
                        results.append(task.result())
                        continue
                    results.append(FetchResult(source=src, success=False,
                                               error=f"{type(exc).__name__}: {exc}"[:200]))
                else:
                    results.append(FetchResult(source=src, success=False, error=OVERALL_TIMEOUT_ERROR))
            for task in tasks:
                if not task.done():
                    task.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)
            return results


def load_sources(path: str) -> list[Source]:
    """从 YAML 配置加载订阅源"""
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}

    sources: list[Source] = []
    for entry in data.get("sources", []):
        if isinstance(entry, str):
            sources.append(Source(url=entry))
        elif isinstance(entry, dict):
            src = Source(
                url=entry["url"],
                name=entry.get("name", ""),
                kind=entry.get("kind", "url"),
                enabled=entry.get("enabled", True),
                ignore_protocols=set(entry.get("ignore_protocols") or []),
                max_nodes=int(entry.get("max_nodes", 0)),
            )
            sources.append(src)
    return sources
