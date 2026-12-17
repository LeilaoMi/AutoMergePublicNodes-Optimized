"""订阅源自动发现的判定逻辑与只读客户端。

判定链固定按下面的顺序执行，任何一环不过都返回可读原因，调用方可原样写进日志：

1. ``repo_rejection_reason``：非 fork、未归档、近 30 天有推送、星标与建库天数双条件
2. ``url_rejection_reason``：https + 代码托管直链白名单，拒绝 userinfo / IP / 短链 / 路径穿越 / 百分号编码路径
3. ``assess_nodes``：先剔私网与云元数据地址，再要求至少 ``min_parsed_nodes`` 个节点、
   其中至少 ``min_new_nodes`` 个池中没有
4. ``connectivity_rejection``：抽样实测至少 ``min_sample_passed`` 个真通且通过率达标
5. ``capacity_remaining``：单次新增数量与活跃源总数封顶

本模块不发起网络请求，除 :class:`GitHubClient` 的默认 transport 外都是纯函数，
便于按门禁逐条写单测。
"""
from __future__ import annotations

import base64
import ipaddress
import json
import re
import urllib.error
import urllib.request
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import quote, unquote, urlencode, urlsplit

import yaml

from core.filtering import filter_ssrf
from core.parser import Node, parse_content
from core.sampling import protocol_priority

ALLOWED_SOURCE_HOSTS = frozenset({
    "raw.githubusercontent.com",
    "gist.githubusercontent.com",
    "cdn.jsdelivr.net",
})

# 白名单本身已经排除了所有短链，这里单独列出只为给出准确原因，避免日志里出现"域名不允许"的模糊说法
SHORT_LINK_HOSTS = frozenset({
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd", "v.gd", "ow.ly",
    "cutt.ly", "shorturl.at", "rb.gy", "t.ly", "tiny.one", "rebrand.ly", "s.id",
})

MAX_SOURCE_URL_LENGTH = 2048
MAX_SOURCE_NAME_LENGTH = 60
DISCOVERY_LOG_KEEP = 30

# owner/repo/ref/path：少于此段数的直链指向整页而非文件内容
MIN_PATH_SEGMENTS = 4

_ALLOWED_EXTENSIONS = frozenset({"", ".txt", ".yaml", ".yml", ".json"})
_EXCLUDED_DIRS = frozenset({
    "node_modules", "tests", "test", "docs", "assets", "asset", "images", "img", "src", "vendor",
})
_EXCLUDED_LEAF_PREFIXES = ("readme", "license", "changelog", "contributing", "security", "funding", "code_of_conduct")
_HINT_TOKENS = frozenset({
    "sub", "subscription", "subscriptions", "v2ray", "vless", "vmess", "trojan", "clash", "mihomo",
    "singbox", "sing-box", "hy2", "hysteria2", "hysteria", "tuic", "ss", "nodes", "node", "proxy",
    "proxies", "config", "configs", "all", "mixed", "merged", "base64", "free", "list",
})
MIN_CANDIDATE_FILE_BYTES = 512
MAX_CANDIDATE_FILE_BYTES = 4 * 1024 * 1024

_HTTP_URL_RE = re.compile(r"https?://[^\s\"'<>()\[\]`]+")
_SOURCE_NAME_BAD_CHARS = re.compile(r"[^A-Za-z0-9._-]+")


class DiscoveryError(RuntimeError):
    """发现了无法继续的现场（缺池子快照、GitHub 全局限流等）。"""


class FileContentError(DiscoveryError):
    """文件取到了但内容无法确认完整（空内容、编码异常、base64 或 UTF-8 解码失败）。"""


@dataclass(frozen=True)
class DiscoveryPolicy:
    min_stars: int = 3
    min_repo_age_days: int = 30
    max_repo_idle_days: int = 30
    min_parsed_nodes: int = 15
    min_new_nodes: int = 10
    sample_size: int = 12
    verify_nodes: int = 40
    min_sample_passed: int = 3
    min_sample_pass_rate: float = 0.10
    max_new_sources: int = 3
    max_active_sources: int = 120
    max_candidates: int = 15
    max_files_per_repo: int = 2
    search_per_page: int = 10


# ============================================================
# 仓库信誉
# ============================================================

def _as_int(value: Any) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def parse_api_time(value: Any) -> datetime | None:
    """解析 GitHub 的 ISO8601 时间；无时区的按 UTC 补齐，保证能和 aware 的 now 相减。"""
    if not isinstance(value, str) or not value:
        return None
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)


@dataclass(frozen=True)
class RepoInfo:
    full_name: str
    stars: int
    fork: bool
    archived: bool
    created_at: datetime | None
    pushed_at: datetime | None
    default_branch: str = "main"

    @classmethod
    def from_api(cls, payload: Mapping[str, Any]) -> RepoInfo | None:
        full_name = payload.get("full_name")
        if not isinstance(full_name, str) or not full_name:
            return None
        return cls(
            full_name=full_name,
            stars=_as_int(payload.get("stargazers_count")),
            fork=payload.get("fork") is True,
            archived=payload.get("archived") is True,
            created_at=parse_api_time(payload.get("created_at")),
            pushed_at=parse_api_time(payload.get("pushed_at")),
            default_branch=str(payload.get("default_branch") or "main"),
        )


def repo_rejection_reason(repo: RepoInfo, now: datetime, policy: DiscoveryPolicy) -> str | None:
    """仓库级门槛；返回 None 表示可进入下一环。"""
    if repo.fork:
        return "repo-fork"
    if repo.archived:
        return "repo-archived"
    if repo.created_at is None or repo.pushed_at is None:
        return "repo-missing-timestamps"
    if now - repo.pushed_at > timedelta(days=policy.max_repo_idle_days):
        return "repo-stale"
    age_days = (now - repo.created_at).days
    if repo.stars < policy.min_stars and age_days < policy.min_repo_age_days:
        return f"repo-young-unstarred:{repo.stars}star/{age_days}d"
    return None


# ============================================================
# URL 白名单
# ============================================================

_RAW_REFS_HEADS_RE = re.compile(r"^(?P<prefix>/[^/]+/[^/]+)/refs/heads/(?P<rest>.*)$")


def normalize_source_url(url: str) -> str:
    """去重用的归一化形式：小写 scheme/host、去掉 userinfo 与 fragment。

    非法端口（如 `:bad`）在这里不能抛异常：调用方会先归一化再判白名单，
    一条带坏端口的 README 链接不应该让整轮发现中断。

    IPv6 主机要保留方括号：`[2001:db8::1]:1234` 与 `[2001:db8::1:1234]` 是两个不同端点，
    去括号后拼出的键会完全一样，把两条独立源误判成重复（validate_config 与发现侧都用这个键）。
    """
    raw = url.strip()
    if not raw:
        return ""
    try:
        parts = urlsplit(raw)
        port = parts.port
    except ValueError:
        return raw
    host = (parts.hostname or "").lower().rstrip(".")
    if not host:
        return raw
    host_part = f"[{host}]" if ":" in host else host
    # https 的默认端口不参与去重：`:443` 与省略端口访问的是同一个端点
    if port is None or (parts.scheme.lower() == "https" and port == 443):
        netloc = host_part
    else:
        netloc = f"{host_part}:{port}"
    path = parts.path
    if host_part == "raw.githubusercontent.com":
        # raw 的 `/refs/heads/<branch>/` 与 `/<branch>/` 指向同一文件。分支写法不同
        # 会让查重键分叉，同一订阅被当成新源再入库一次（配置里两种写法并存）。
        path = _RAW_REFS_HEADS_RE.sub(r"\g<prefix>/\g<rest>", path, count=1)
    query = f"?{parts.query}" if parts.query else ""
    return f"{parts.scheme.lower()}://{netloc}{path}{query}"


def source_identity(url: str) -> str:
    """配置契约承认的「同一条源」身份：`validate_config` 查重与 rebase 合并都按它分条。

    只做归一化不够，配置契约自己承认两类例外：
    - userinfo 参与身份：同主机同路径、不同凭据会取到不同订阅（抓取时 aiohttp 会用这份凭据），
      不能算重复；
    - 含日期模板（`%`）的 URL 按原串比较：抓取前会 `strftime` 展开（`core/fetcher.py`），
      主机里的 `%Y` 与 `%y` 展开成 2026 / 26 两个不同主机，主机小写化会把它们合成一个键。

    合并侧另写一套身份规则就会和查重脱节：`--write` 会把一条源的停用按归一化键广播给
    配置契约认为是另一条的源，而 `validate_config` 拦不住。
    """
    stripped = url.strip()
    if "%" in stripped:
        return stripped
    identity = normalize_source_url(stripped) or stripped
    try:
        userinfo = urlsplit(stripped).netloc.rpartition("@")[0]
    except ValueError:
        return identity
    return f"{userinfo}@{identity}" if userinfo else identity


def url_rejection_reason(url: str) -> str | None:
    """订阅 URL 的准入检查；返回 None 表示可进入试抓。"""
    raw = url.strip()
    if not raw:
        return "url-empty"
    if len(raw) > MAX_SOURCE_URL_LENGTH:
        return "url-too-long"
    try:
        parts = urlsplit(raw)
        _ = parts.port  # 非法端口在这里抛 ValueError
    except ValueError:
        return "url-invalid"
    if parts.username or parts.password:
        return "url-credentials"
    if parts.scheme.lower() != "https":
        return f"url-not-https:{parts.scheme or 'none'}"
    host = (parts.hostname or "").lower().rstrip(".")
    if not host:
        return "url-missing-host"
    if not host.isascii():
        return "url-non-ascii-host"
    try:
        ipaddress.ip_address(host)
    except ValueError:
        pass
    else:
        return "url-ip-host"
    if host in SHORT_LINK_HOSTS:
        return "url-short-link"
    if host not in ALLOWED_SOURCE_HOSTS:
        return f"url-host-not-allowed:{host}"
    segments = [segment for segment in unquote(parts.path).split("/") if segment]
    if any(segment in {".", ".."} for segment in segments):
        return "url-path-traversal"
    if len(segments) < MIN_PATH_SEGMENTS:
        return "url-path-too-shallow"
    if any(not segment.isascii() for segment in segments):
        return "url-non-ascii-path"
    # fetcher.Source.resolved_url 把含 % 的整个 URL 交给 strftime（查询参数也会被改写），
    # 所以任何位置有百分号编码都在试抓前拒掉
    if "%" in raw:
        return "url-encoded-url"
    return None


def extract_whitelisted_urls(text: str, limit: int) -> list[str]:
    """从 README 等文本里挑出可直接抓取的订阅直链，按出现顺序去重。"""
    found: list[str] = []
    seen: set[str] = set()
    for match in _HTTP_URL_RE.finditer(text):
        url = match.group(0).rstrip(".,;:!?")
        key = normalize_source_url(url)
        if not key or key in seen:
            continue
        if url_rejection_reason(url) is not None:
            continue
        seen.add(key)
        found.append(url)
        if len(found) >= limit:
            break
    return found


# ============================================================
# 仓库文件树
# ============================================================

@dataclass(frozen=True)
class TreeFile:
    path: str
    size: int


def score_tree_path(path: str, size: int) -> int | None:
    """给仓库里的文件打分；返回 None 表示不可能是订阅文件。"""
    parts = path.split("/")
    leaf = parts[-1]
    stem, dot, suffix = leaf.rpartition(".")
    extension = f".{suffix.lower()}" if dot else ""
    if not dot:
        stem = leaf
    if extension not in _ALLOWED_EXTENSIONS:
        return None
    if leaf.lower().startswith(_EXCLUDED_LEAF_PREFIXES):
        return None
    if any(part.startswith(".") for part in parts):
        return None
    if any(part.lower() in _EXCLUDED_DIRS for part in parts[:-1]):
        return None
    if size < MIN_CANDIDATE_FILE_BYTES or size > MAX_CANDIDATE_FILE_BYTES:
        return None
    depth = len(parts) - 1
    score = 3 if depth == 0 else (1 if depth == 1 else -1)
    tokens = {token for token in re.split(r"[^A-Za-z0-9]+", stem.lower()) if token}
    if tokens & {"sub", "subscription", "subscriptions"}:
        score += 5
    if tokens & _HINT_TOKENS:
        score += 3
    if extension in (".yaml", ".yml"):
        score += 2
    elif extension == ".txt":
        score += 1
    return score


def rank_candidate_paths(files: Sequence[TreeFile]) -> list[str]:
    """按分数排好序的候选文件（不截断）。

    名额必须等 URL 白名单、黑名单与已配置过滤都做完再截：先截再过滤会让一两个
    拼出 `%20` 或已存在的文件占满名额，合格文件与 README 兜底都轮不到。
    """
    scored: list[tuple[int, str]] = []
    for item in files:
        score = score_tree_path(item.path, item.size)
        if score is not None:
            scored.append((score, item.path))
    scored.sort(key=lambda pair: (-pair[0], pair[1]))
    return [path for _, path in scored]


def select_candidate_paths(files: Sequence[TreeFile], *, max_paths: int) -> list[str]:
    """按分数取前 N 个候选文件。发现流程不用它：那边要先过滤 URL 再占名额，
    走的是 :func:`rank_candidate_paths`；这里保留纯排序+截断的版本供断言风格使用。"""
    if max_paths <= 0:
        return []
    return rank_candidate_paths(files)[:max_paths]


def build_raw_url(repo_full_name: str, branch: str, path: str) -> str:
    return (
        f"https://raw.githubusercontent.com/{repo_full_name}/"
        f"{quote(branch, safe='')}/{quote(path, safe='/')}"
    )


# ============================================================
# 来源命名
# ============================================================

def build_source_name(repo_full_name: str, path: str) -> str:
    owner = repo_full_name.split("/")[0] or "source"
    leaf = path.rsplit("/", 1)[-1]
    stem = leaf.split(".", 1)[0] or "sub"
    name = _SOURCE_NAME_BAD_CHARS.sub("-", f"{owner}-{stem}").strip("-.")
    return name[:MAX_SOURCE_NAME_LENGTH] or "source"


def unique_source_name(name: str, taken: set[str]) -> str:
    if name not in taken:
        return name
    for index in range(2, 100):
        suffix = f"-{index}"
        candidate = name[: MAX_SOURCE_NAME_LENGTH - len(suffix)] + suffix
        if candidate not in taken:
            return candidate
    raise DiscoveryError(f"cannot allocate a unique source name for {name}")


# ============================================================
# 试抓结果判定
# ============================================================

@dataclass(frozen=True)
class NodeAssessment:
    parsed: int
    duplicate: int
    ssrf_blocked: int
    unique_nodes: tuple[Node, ...]

    @property
    def new_nodes(self) -> int:
        return len(self.unique_nodes)


def assess_nodes(text: str, pool_fingerprints: set[str], policy: DiscoveryPolicy) -> tuple[str | None, NodeAssessment]:
    """解析订阅内容，剔除私网节点后对照现有池子算净新增。"""
    nodes = parse_content(text)
    usable, ssrf_blocked = filter_ssrf(nodes)
    unique: list[Node] = []
    seen: set[str] = set()
    for node in usable:
        fingerprint = node.fingerprint()
        if fingerprint in pool_fingerprints or fingerprint in seen:
            continue
        seen.add(fingerprint)
        unique.append(node)
    assessment = NodeAssessment(
        parsed=len(nodes),
        duplicate=len(usable) - len(unique),
        ssrf_blocked=ssrf_blocked,
        unique_nodes=tuple(unique),
    )
    # 「至少 15 个有效节点」按剔除私网/云元数据后的数量算：否则堆 5 个 127.0.0.1
    # 就能把只有 10 个公网节点的订阅送过门槛，而同样这 10 个节点单独提交会被拒。
    if len(usable) < policy.min_parsed_nodes:
        return f"too-few-nodes:{len(usable)}<{policy.min_parsed_nodes}", assessment
    if len(unique) < policy.min_new_nodes:
        return f"too-few-net-new-nodes:{len(unique)}<{policy.min_new_nodes}", assessment
    return None, assessment


def select_sample(nodes: Sequence[Node], limit: int) -> list[Node]:
    """按协议轮转取样，保证小众协议也能拿到测试名额；排序键固定，结果可复现。"""
    if limit <= 0:
        return []
    if len(nodes) <= limit:
        return list(nodes)
    groups: dict[str, list[Node]] = {}
    for node in sorted(nodes, key=lambda item: (protocol_priority(item.type), item.fingerprint())):
        groups.setdefault(node.type, []).append(node)
    order = sorted(groups, key=protocol_priority)
    picked: list[Node] = []
    index = 0
    while len(picked) < limit:
        progressed = False
        for node_type in order:
            if len(picked) >= limit:
                break
            if index < len(groups[node_type]):
                picked.append(groups[node_type][index])
                progressed = True
        if not progressed:
            break
        index += 1
    return picked


def connectivity_rejection(passed: int, sample_size: int, policy: DiscoveryPolicy) -> str | None:
    if sample_size <= 0:
        return "no-sample"
    pass_rate = passed / sample_size
    if passed < policy.min_sample_passed or pass_rate < policy.min_sample_pass_rate:
        return f"low-connectivity:{passed}/{sample_size}"
    return None


# ============================================================
# 容量与配置写入
# ============================================================

@dataclass(frozen=True)
class AcceptedSource:
    url: str
    name: str
    parsed_nodes: int
    new_nodes: int
    sample_size: int
    sample_passed: int


def count_active_sources(entries: Iterable[Mapping[str, Any]]) -> int:
    total = 0
    for entry in entries:
        if entry.get("enabled") is False:
            continue
        if str(entry.get("url") or "").strip():
            total += 1
    return total


def capacity_remaining(active_sources: int, policy: DiscoveryPolicy) -> int:
    """本轮还能新增几个源：单次上限与总数封顶取小。"""
    return max(0, min(policy.max_new_sources, policy.max_active_sources - active_sources))


def build_source_entry(source: AcceptedSource, discovered: date) -> dict[str, Any]:
    return {
        "url": source.url,
        "name": source.name,
        "kind": "url",
        "discovered": discovered.isoformat(),
    }


_SOURCES_KEY_RE = re.compile(r"^(?P<indent>[ \t]*)sources[ \t]*:(?P<rest>.*)$")


def _split_yaml_comment(text: str) -> tuple[str, str]:
    """把 `值 # 注释` 拆成 (值, 注释)；引号里的 `#` 不算注释，行尾空白留在值里。"""
    quote = ""
    for index, char in enumerate(text):
        if quote:
            if char == quote:
                quote = ""
            continue
        if char in "\"'":
            quote = char
        elif char == "#" and (index == 0 or text[index - 1] in " \t"):
            return text[:index], text[index:]
    return text, ""


def _indent_of(line: str) -> str:
    return line[: len(line) - len(line.lstrip(" \t"))]


def _render_source_items(
    entries: Sequence[Mapping[str, Any]], item_indent: str, continuation_indent: str
) -> list[str]:
    lines: list[str] = []
    for entry in entries:
        lines.append(f"{item_indent}- url: {entry['url']}\n")
        lines.append(f"{continuation_indent}name: {entry['name']}\n")
        lines.append(f"{continuation_indent}kind: {entry.get('kind', 'url')}\n")
        if entry.get("discovered"):
            lines.append(f"{continuation_indent}discovered: {entry['discovered']}\n")
    return lines


def _sources_key_line(lines: list[str]) -> int | None:
    """定位顶层 `sources` 键所在行（0 基）。

    用 YAML 根映射判断，不认嵌套映射里的同名键：`metadata: {sources: []}` 在前时，按正则
    找「第一个 sources:」会把新源追加到 metadata 下面，而校验器读的是顶层列表。
    文档解析不了（重复键等）时回退到正则，此时追加本来也只能 fail-closed。
    """
    try:
        root = yaml.compose("".join(lines))
    except yaml.YAMLError:
        root = None
    if isinstance(root, yaml.MappingNode):
        for key_node, _ in root.value:
            if isinstance(key_node, yaml.ScalarNode) and key_node.value == "sources":
                return key_node.start_mark.line
        return None
    return next((i for i, line in enumerate(lines) if _SOURCES_KEY_RE.match(line.rstrip("\n"))), None)


def _sources_last_item_end_line(config_text: str) -> int | None:
    """`sources` 列表最后一个条目最后一行内容所在行（0 基）。

    按 YAML 标量节点的结束位置算，不逐行猜注释：块标量里的 `# second` 是值的一部分，
    当注释跳过会把新条目插进块标量中间，静默改掉已有条目；条目之后更深缩进的注释行
    则接在块尾，留给下一个键。容器节点的 end_mark 会被尾部注释拉到文件末尾，所以只取
    标量节点的结束位置。
    """
    try:
        root = yaml.compose(config_text)
    except yaml.YAMLError:
        return None
    if not isinstance(root, yaml.MappingNode):
        return None
    node = next(
        (value for key, value in root.value if isinstance(key, yaml.ScalarNode) and key.value == "sources"),
        None,
    )
    if not isinstance(node, yaml.SequenceNode) or not node.value:
        return None
    last_line = -1
    seen: set[int] = set()
    stack: list[yaml.Node] = [node.value[-1]]
    while stack:
        current = stack.pop()
        # 自引用别名（`&self [*self]`）的节点图有环，按节点身份去重才不会死循环
        if id(current) in seen:
            continue
        seen.add(id(current))
        if isinstance(current, yaml.ScalarNode):
            # column == 0 说明标量在上一行末结束（行尾换行把结束位置推到了下一行开头）
            last_line = max(last_line, current.end_mark.line - (1 if current.end_mark.column == 0 else 0))
        elif getattr(current, "flow_style", False) and isinstance(
            current, (yaml.MappingNode, yaml.SequenceNode)
        ):
            # 流式容器（跨行 `{ ... }` / `[ ... ]`）必须取到闭合括号那一行；只看标量会把
            # 插入点落在 `}` 之前，拆坏最后一个条目。块容器的 end_mark 会被尾部注释拉到文末，
            # 所以块容器仍只按标量算。
            last_line = max(last_line, current.end_mark.line - (1 if current.end_mark.column == 0 else 0))
        elif isinstance(current, yaml.MappingNode):
            stack.extend(value for _, value in current.value)
            stack.extend(key for key, _ in current.value)
        elif isinstance(current, yaml.SequenceNode):
            stack.extend(current.value)
    return last_line if last_line >= 0 else None


def _sources_block_layout(config_text: str, lines: list[str], key_index: int) -> tuple[str, str, int] | None:
    """探测 `sources:` 块的条目缩进与插入行号（续行缩进固定为条目缩进 + 2）。

    条目缩进取块里的第一条条目行；插入点取最后一个条目的结构化结束位置（见
    `_sources_last_item_end_line`），块尾注释留在原位。
    续行缩进不根据既有行推断：块标量的内容行（`- url: >-` 下一行的 4 空格）与嵌套
    列表项（`- ignore_protocols:` 下面的 `    - ssr`）都会把推断带偏，渲染出非法 YAML。
    YAML 里 `- url:` 的兄弟键只能落在条目缩进 + 2 这一列，直接按它写就对了。
    块里还没有条目时返回 None，调用方据此按键缩进自己定。
    """
    item_indent: str | None = None
    for index in range(key_index + 1, len(lines)):
        stripped = lines[index].strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("-"):
            item_indent = _indent_of(lines[index])
        break
    if item_indent is None:
        return None
    end_line = _sources_last_item_end_line(config_text)
    if end_line is None:
        return None
    return item_indent, f"{item_indent}  ", end_line + 1


def append_source_entries(config_text: str, entries: Sequence[Mapping[str, Any]]) -> str:
    """把新条目插到 sources 列表末尾，沿用现有缩进与注释；已有文本逐字节保留。

    兼容零缩进（本仓库现有写法）、两空格缩进、块内注释、`sources: # 注释`、
    带行尾注释的 `sources: []`。非空流式列表（`sources: [...]`）无法安全追加，直接报错。
    """
    if not entries:
        return config_text
    lines = config_text.splitlines(keepends=True)
    key_index = _sources_key_line(lines)
    if key_index is None:
        raise DiscoveryError("配置里没有 sources 键，无法追加")
    key_match = _SOURCES_KEY_RE.match(lines[key_index].rstrip("\n"))
    if key_match is None:
        raise DiscoveryError("sources 行无法解析，无法追加")
    key_indent = key_match.group("indent")
    rest_raw = key_match.group("rest")
    value_part, comment_part = _split_yaml_comment(rest_raw)
    value = value_part.strip()

    if value == "[]":
        # 展开成块列表：保留行尾注释，缩进比键多一级
        remainder = (value_part.replace("[]", "", 1) + comment_part).rstrip()
        indent = f"{key_indent}  "
        replacement = [
            f"{key_indent}sources:{remainder}\n",
            *_render_source_items(entries, indent, f"{indent}  "),
        ]
        return "".join([*lines[:key_index], *replacement, *lines[key_index + 1:]])
    if value:
        raise DiscoveryError(f"sources 不是块列表（{value}），无法安全追加")

    layout = _sources_block_layout(config_text, lines, key_index)
    if layout is None:
        item_indent, continuation_indent, insert_at = f"{key_indent}  ", f"{key_indent}    ", key_index + 1
    else:
        item_indent, continuation_indent, insert_at = layout
    if not lines[insert_at - 1].endswith("\n"):
        lines[insert_at - 1] += "\n"
    new_items = _render_source_items(entries, item_indent, continuation_indent)
    return "".join([*lines[:insert_at], *new_items, *lines[insert_at:]])


def sources_list_is_valid(config_text: str) -> bool:
    """合法空列表（sources: []）与解析失败要分开：前者可以继续发现第一个源。"""
    try:
        payload = yaml.safe_load(config_text)
    except yaml.YAMLError:
        return False
    return isinstance(payload, dict) and isinstance(payload.get("sources"), list)


def parse_sources_config(config_text: str) -> tuple[bool, list[Mapping[str, Any]]]:
    """解析 sources.yaml，返回 (结构是否可用, 条目列表)。

    合法的空列表（`sources: []`）与解析失败必须分开：前者可以继续发现第一个源，
    后者说明这份文本不能用来判定黑名单——历史版本这一侧要据此 fail-closed。
    """
    try:
        payload = yaml.safe_load(config_text)
    except yaml.YAMLError:
        return False, []
    if not isinstance(payload, dict):
        return False, []
    raw_entries = payload.get("sources")
    if not isinstance(raw_entries, list):
        return False, []
    entries: list[Mapping[str, Any]] = []
    for entry in raw_entries:
        if isinstance(entry, str):
            entries.append({"url": entry})
        elif isinstance(entry, dict):
            entries.append(entry)
    return True, entries


def load_sources_entries(config_text: str) -> list[Mapping[str, Any]]:
    """把 sources.yaml 解析成映射列表；字符串条目按 url 归一成映射。无法解析时返回空列表。"""
    return parse_sources_config(config_text)[1]


def _urls_from_lines(config_text: str) -> set[str]:
    """YAML 坏掉时的兼底：逐行读 `- url: ...`，不用正则避免回溯。"""
    urls: set[str] = set()
    for line in config_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("-"):
            stripped = stripped[1:].strip()
        if not stripped.startswith("url:"):
            continue
        value = stripped[len("url:"):].strip().strip("'\"")
        if value:
            urls.add(normalize_source_url(value))
    return {url for url in urls if url}


def _urls_from_entries(entries: Iterable[Mapping[str, Any]]) -> set[str]:
    urls: set[str] = set()
    for entry in entries:
        url = entry.get("url")
        if isinstance(url, str) and url.strip():
            urls.add(normalize_source_url(url))
    return urls


def extract_source_urls(config_text: str) -> set[str]:
    parsed, entries = parse_sources_config(config_text)
    if not parsed:
        return _urls_from_lines(config_text)
    return _urls_from_entries(entries)


def disabled_source_urls(config_text: str) -> set[str]:
    urls: set[str] = set()
    for entry in load_sources_entries(config_text):
        if entry.get("enabled") is not False:
            continue
        url = entry.get("url")
        if isinstance(url, str) and url.strip():
            urls.add(normalize_source_url(url))
    return urls


def historical_removed_urls(
    revisions: Iterable[tuple[str, str]], current_text: str
) -> set[str]:
    """历史上出现过、现在已不在配置里的 URL：这些是曾被移除或停用过的源。

    `revisions` 是 (commit SHA, 该版本的配置文本)。某个历史版本解析不了就说明黑名单
    重建不完整（`- https://…` 这类字符串条目会整条漏掉），此时带 SHA 抛错中止本轮，
    不拿不完整的黑名单入库。
    """
    ever_present: set[str] = set()
    for sha, text in revisions:
        parsed, entries = parse_sources_config(text)
        if not parsed:
            raise DiscoveryError(
                f"历史版本 {sha} 的 sources.yaml 无法解析，黑名单无法保证完整，本轮不入库；"
                "请修复该提交里的配置后重试"
            )
        ever_present |= _urls_from_entries(entries)
    return ever_present - extract_source_urls(current_text)


# ============================================================
# 发现日志
# ============================================================

def load_discovery_log(path: str | Path) -> list[dict[str, Any]]:
    """读发现日志。只有文件不存在才算空历史；其余读取/解析失败一律抛错。

    `--apply` 写日志时用这份历史拼新文件，把损坏读成空历史会让旧日志被只含本轮记录
    的新内容整份替换，旧条目静默丢失（只能翻 Git 历史找回）。
    """
    try:
        raw = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    except (OSError, UnicodeDecodeError) as exc:
        raise DiscoveryError(f"发现日志 {path} 无法读取：{exc}") from exc
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise DiscoveryError(f"发现日志 {path} 不是合法 JSON：{exc}") from exc
    if isinstance(payload, dict):
        runs = payload.get("runs")
    elif isinstance(payload, list):
        # 兼容旧格式：顶层直接是记录数组
        runs = payload
    else:
        runs = None
    if not isinstance(runs, list):
        raise DiscoveryError(f"发现日志 {path} 结构不合格：缺少 runs 列表")
    return [run for run in runs if isinstance(run, dict)]


def append_discovery_log(
    records: Sequence[Mapping[str, Any]],
    record: Mapping[str, Any],
    keep: int = DISCOVERY_LOG_KEEP,
) -> list[dict[str, Any]]:
    merged = [dict(item) for item in records]
    merged.append(dict(record))
    return merged[-max(keep, 1):]


def dump_discovery_log(records: Sequence[Mapping[str, Any]]) -> str:
    return json.dumps({"runs": list(records)}, ensure_ascii=False, indent=2) + "\n"


# ============================================================
# GitHub 只读客户端
# ============================================================

Transport = Callable[[str], tuple[int, bytes]]


HISTORY_COMMITS_PER_PAGE = 100  # GitHub commits API 的单页上限


@dataclass(frozen=True)
class CommitHistory:
    shas: list[str]
    truncated: bool


class GitHubClient:
    """只读 GitHub REST 客户端；transport 可替换，单测不联网。"""

    def __init__(self, token: str | None = None, transport: Transport | None = None, timeout: float = 30.0) -> None:
        self.token = token
        self.timeout = timeout
        self._transport: Transport = transport or self._http_get
        self.errors: list[str] = []

    def _http_get(self, url: str) -> tuple[int, bytes]:
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "autonodes-discovery/1.0",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        request = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                return response.status, response.read()
        except urllib.error.HTTPError as exc:
            return exc.code, exc.read()
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            self.errors.append(f"transport-error:{type(exc).__name__}")
            return 0, b""

    def _get_json_or_error(self, path: str) -> tuple[Any | None, str | None]:
        status, body = self._transport(f"https://api.github.com{path}")
        if status != 200:
            return None, f"http-{status}:{path}"
        try:
            return json.loads(body), None
        except (json.JSONDecodeError, UnicodeDecodeError):
            return None, f"bad-json:{path}"

    def _get_json(self, path: str) -> Any | None:
        payload, error = self._get_json_or_error(path)
        if error:
            self.errors.append(error)
        return payload

    def search_repositories(self, query: str, per_page: int = 10) -> list[RepoInfo]:
        params = urlencode({"q": query, "sort": "updated", "order": "desc", "per_page": per_page})
        payload = self._get_json(f"/search/repositories?{params}")
        if not isinstance(payload, dict):
            return []
        items = payload.get("items")
        if not isinstance(items, list):
            return []
        repos: list[RepoInfo] = []
        for item in items:
            if not isinstance(item, dict):
                continue
            repo = RepoInfo.from_api(item)
            if repo is not None:
                repos.append(repo)
        return repos

    def list_tree(self, full_name: str, ref: str) -> list[TreeFile]:
        payload = self._get_json(f"/repos/{full_name}/git/trees/{quote(ref, safe='')}?recursive=1")
        if not isinstance(payload, dict):
            return []
        items = payload.get("tree")
        if not isinstance(items, list):
            return []
        files: list[TreeFile] = []
        for item in items:
            if not isinstance(item, dict) or item.get("type") != "blob":
                continue
            path = item.get("path")
            if isinstance(path, str) and path:
                files.append(TreeFile(path=path, size=_as_int(item.get("size"))))
        return files

    def get_repo(self, full_name: str) -> RepoInfo | None:
        """取单个仓库的元数据；README 里指向别家仓库的直链也要过同一套信誉门槛。"""
        payload = self._get_json(f"/repos/{full_name}")
        if not isinstance(payload, dict):
            return None
        return RepoInfo.from_api(payload)

    def list_file_commits(self, full_name: str, path: str, limit: int = 300) -> CommitHistory:
        """列出改动过某个文件的提交（新→旧），用于重建历史 URL 黑名单。

        只把空数组当“历史结束”：非空短页也可能还有下一页，短页直接返回会拿不完整的
        黑名单入库。每页至少贡献一条，累计超过 `limit` 就停，所以请求次数最多
        `limit + 1` 次、由 `limit` 封顶，不另设固定页数上限——否则 `--history-commits`
        调大到 1000 以上也拉不到东西，而报错却让用户继续调大。非数组响应与缺 `sha` 的
        条目都记进 ``self.errors`` 并标 truncated，调用方据此中止本轮，不用部分历史入库。
        """
        if limit <= 0:
            return CommitHistory(shas=[], truncated=True)
        per_page = min(limit + 1, HISTORY_COMMITS_PER_PAGE)
        shas: list[str] = []
        page = 0
        while True:
            page += 1
            params = urlencode({"path": path, "per_page": per_page, "page": page})
            payload = self._get_json(f"/repos/{full_name}/commits?{params}")
            if payload is None:
                # 非 200 或坏 JSON，`_get_json` 已经记过错误：不把失败当成“没更多了”
                return CommitHistory(shas=shas[:limit], truncated=True)
            if not isinstance(payload, list):
                self.errors.append(f"bad-commits-page:{page}")
                return CommitHistory(shas=shas[:limit], truncated=True)
            if not payload:
                return CommitHistory(shas=shas[:limit], truncated=False)
            for item in payload:
                if not isinstance(item, dict) or not isinstance(item.get("sha"), str) or not item["sha"]:
                    self.errors.append(f"bad-commit-item:{page}")
                    return CommitHistory(shas=shas[:limit], truncated=True)
                shas.append(item["sha"])
            if len(shas) > limit:
                # 末页不足一页也要先看累计数：多出来的那一条就说明历史已经超过上限
                return CommitHistory(shas=shas[:limit], truncated=True)

    def file_text(self, full_name: str, path: str, ref: str) -> str | None:
        """取某个提交里的文件文本。

        该提交里文件不存在（404）返回 None 且不计错误：这是“这个版本没有内容”的真实语义。
        其余拿不到内容的异常（响应不是对象、编码不是 base64、内容为空、base64 或 UTF-8
        解码失败）一律抛 :class:`FileContentError` 中止本轮，绝不把“没读到”当成“没有记录”，
        否则被移除的源会因为历史版本读不出来而被重新启用。
        """
        payload, error = self._get_json_or_error(
            f"/repos/{full_name}/contents/{quote(path, safe='/')}?ref={quote(ref, safe='')}"
        )
        if error:
            if not error.startswith("http-404:"):
                self.errors.append(error)
            return None
        if not isinstance(payload, dict):
            raise FileContentError(f"{path}@{ref} 的响应不是对象")
        if payload.get("encoding") != "base64":
            raise FileContentError(f"{path}@{ref} 的编码不是 base64（{payload.get('encoding')!r}）")
        content = payload.get("content")
        if not isinstance(content, str) or not content.strip():
            raise FileContentError(f"{path}@{ref} 的内容为空")
        try:
            # GitHub 每 60 字符插一个换行，严格模式必须先去掉空白
            raw = base64.b64decode("".join(content.split()), validate=True)
        except (ValueError, TypeError) as exc:
            raise FileContentError(f"{path}@{ref} 的 base64 无法解码：{exc}") from exc
        try:
            return raw.decode("utf-8", errors="strict")
        except UnicodeDecodeError as exc:
            raise FileContentError(f"{path}@{ref} 不是合法 UTF-8：{exc}") from exc
