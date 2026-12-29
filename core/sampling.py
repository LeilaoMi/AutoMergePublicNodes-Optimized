"""Sampling helpers for real proxy tests."""
from __future__ import annotations

import ipaddress
from collections import Counter
from collections.abc import Callable

from core.parser import Node

# 协议优先级（数字越小越好；reality > hy2 > tuic > trojan > vmess > ss）
PROTO_PRIORITY = {
    "vless": 0, "hysteria2": 1, "tuic": 2, "trojan": 3,
    "vmess": 4, "anytls": 4,
    "shadowsocks": 5, "shadowsocksr": 6,
    "socks": 7, "http": 7,
}


def protocol_priority(t: str) -> int:
    return PROTO_PRIORITY.get(t, 9)


def network_bucket(server: str) -> str:
    """节点服务器的网段桶：IPv4 按 /24、IPv6 按 /64、域名按主机名。

    同一服务商批量放出的节点常挤在同一网段，整段被封时一损俱损；
    选池限流以桶为单位。域名不解析 DNS（解析结果会变、还多一轮网络
    往返），同域名节点天然同桶。IPv4-mapped IPv6 先还原成 IPv4，
    免得同一台机器换个写法就绕过限流。
    """
    host = server.strip().lower().rstrip(".")
    if host.startswith("[") and host.endswith("]"):
        host = host[1:-1]
    try:
        ip = ipaddress.ip_address(host.split("%", 1)[0])
    except ValueError:
        return host
    if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    prefix = 24 if isinstance(ip, ipaddress.IPv4Address) else 64
    return str(ipaddress.ip_network(f"{ip}/{prefix}", strict=False))


def select_diverse[T](
    items: list[T],
    limit: int,
    key_of: Callable[[T], tuple[int, str]],
    window_mult: int | None = 3,
) -> list[T]:
    """从已按评分排序的池子里选 limit 个，限制单端口、单网段的占比。

    2026-12-29 实测：真测通过池 1110 个里 986 个挤在 52014/19999
    两个端口，按评分直接取前 N 会让国内检查额度与 global 订阅都被
    这两批占满，其余端口（443 的国内可达率实测 2/8，这两批 1/387）
    长期排不进来。

    规则：单端口至多 max(2, limit//5)、单网段至多 max(3, limit//20)；
    供给不足时逐轮把上限翻倍放宽，直到补满 limit——限流只改构成，
    不浪费名额。结果保持原评分顺序。

    window_mult 限定只从池子前 limit*window_mult 个里选（输出订阅用，
    避免为凑多样性把排名垫底的节点拉进来）；None 表示全池探索
    （国内检查用，目的是找可达节点，排名靠后也值得测）。
    """
    if limit <= 0 or not items:
        return []
    if len(items) <= limit:
        return list(items)
    if window_mult is None or window_mult <= 0:
        window = items
    else:
        window = items[: limit * window_mult]
    keys = [key_of(item) for item in window]
    port_cap = max(2, limit // 5)
    net_cap = max(3, limit // 20)
    chosen: list[int] = []
    port_counts: Counter[int] = Counter()
    net_counts: Counter[str] = Counter()
    remaining = list(range(len(window)))
    while len(chosen) < limit and remaining:
        deferred: list[int] = []
        for idx in remaining:
            if len(chosen) >= limit:
                break
            port, bucket = keys[idx]
            if port_counts[port] >= port_cap or net_counts[bucket] >= net_cap:
                deferred.append(idx)
                continue
            chosen.append(idx)
            port_counts[port] += 1
            net_counts[bucket] += 1
        if len(chosen) >= limit or len(deferred) == len(remaining):
            remaining = deferred
            break
        remaining = deferred
        port_cap *= 2
        net_cap *= 2
    if len(chosen) < limit:
        # 窗口内供给仍不足（或无进展兜底）：按原顺序补满，不浪费名额
        chosen_set = set(chosen)
        for idx in remaining + list(range(len(window), len(items))):
            if len(chosen) >= limit:
                break
            if idx not in chosen_set:
                chosen.append(idx)
                chosen_set.add(idx)
    return [items[idx] for idx in sorted(chosen)]


def sample_for_real_test(nodes: list[Node], tcp_latency: dict[str, float], limit: int) -> list[Node]:
    if limit <= 0 or len(nodes) <= limit:
        return nodes

    by_type: dict[str, list[Node]] = {}
    for n in nodes:
        by_type.setdefault(n.type, []).append(n)
    for lst in by_type.values():
        lst.sort(key=lambda n: tcp_latency.get(n.fingerprint(), float("inf")))

    sampled: list[Node] = []
    used = set()
    per = max(limit // max(len(by_type), 1), 1)
    for t in sorted(by_type, key=protocol_priority):
        for n in by_type[t][:per]:
            if len(sampled) >= limit:
                return sampled
            fp = n.fingerprint()
            if fp not in used:
                sampled.append(n)
                used.add(fp)

    remaining = [
        n for n in nodes
        if n.fingerprint() not in used
    ]
    remaining.sort(key=lambda n: (tcp_latency.get(n.fingerprint(), float("inf")), protocol_priority(n.type)))
    sampled.extend(remaining[:max(limit - len(sampled), 0)])
    return sampled[:limit]


def sample_for_real_test_weighted(
    nodes: list[Node],
    tcp_latency: dict[str, float],
    limit: int,
    node_source_map: dict[str, str],
    protocol_rates: dict[str, float],
    source_rates: dict[str, float],
    explore_ratio: float = 0.15,
) -> list[Node]:
    if limit <= 0 or len(nodes) <= limit:
        return nodes
    base_quota = max(limit // 5, 1)
    sampled = sample_for_real_test(nodes, tcp_latency, min(base_quota, limit))
    used = {n.fingerprint() for n in sampled}

    # 探索配额：每个来源轮流取 TCP 最快的节点，避免"历史分低 → 不被测 → 分数永远低"的反馈环
    explore_quota = max(int(limit * explore_ratio), 0)
    if explore_quota > 0:
        by_source: dict[str, list[Node]] = {}
        for n in nodes:
            fp = n.fingerprint()
            if fp in used:
                continue
            by_source.setdefault(node_source_map.get(fp, ""), []).append(n)
        for lst in by_source.values():
            lst.sort(key=lambda n: tcp_latency.get(n.fingerprint(), float("inf")))
        # 没有历史数据的来源优先
        order = sorted(by_source, key=lambda src: (src in source_rates, src))
        added = 0
        idx = 0
        while added < explore_quota and any(idx < len(by_source[src]) for src in order):
            for src in order:
                if added >= explore_quota or len(sampled) >= limit:
                    break
                if idx < len(by_source[src]):
                    n = by_source[src][idx]
                    sampled.append(n)
                    used.add(n.fingerprint())
                    added += 1
            idx += 1

    def score(n: Node) -> tuple[float, float, int]:
        fp = n.fingerprint()
        src = node_source_map.get(fp, "")
        source_rate = source_rates.get(src, 0.5)
        protocol_rate = protocol_rates.get(n.type, 0.5)
        latency = tcp_latency.get(fp, float("inf"))
        return (-(source_rate * 0.7 + protocol_rate * 0.3), latency, protocol_priority(n.type))

    remaining = [n for n in nodes if n.fingerprint() not in used]
    remaining.sort(key=score)
    sampled.extend(remaining[:max(limit - len(sampled), 0)])
    return sampled[:limit]
