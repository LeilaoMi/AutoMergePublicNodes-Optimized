# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-30 19:50:00 |
| 运行耗时 | 354.1s |
| 订阅源总数 | 86 |
| 健康订阅源 | 86 |
| 原始节点 | 77618 |
| 去重后节点 | 27277 |
| TCP 可达 | 3000 |
| 真实可用 | 868 |
| Verified 输出 | 10 |
| Global 输出 | 300 |
| All 输出 | 27277 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 8.4 |
| geo | 1.6 |
| tcp | 61.8 |
| probe | 106.3 |
| real_test | 133.4 |
| china_check | 28.3 |
| write_verified | 0.0 |
| generate | 14.5 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 43488 |
| vmess | 15411 |
| shadowsocks | 13319 |
| trojan | 3112 |
| hysteria2 | 1396 |
| http | 561 |
| shadowsocksr | 194 |
| socks | 61 |
| hysteria | 36 |
| tuic | 22 |
| anytls | 18 |

## 评分权重

| 因子 | 权重 |
| --- | --- |
| latency | 25.0 |
| jitter | 15.0 |
| tcp | 10.0 |
| speed | 10.0 |
| fingerprint_resistance | 5.0 |
| protocol_history | 15.0 |
| source_history | 20.0 |

## Top 节点评分

| 评分 | 协议 | 延迟(ms) | 抖动(ms) | 延迟分 | 抖动分 | TCP分 | 协议历史分 | 来源历史分 | 来源 | 服务器 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 92.8 | vless | 215.5 | 2.4 | 22.79 | 14.91 | 10.0 | 10.34 | 14.76 | Au1rxx-base64 | 172.233.137.94 |
| 92.52 | vless | 204.9 | 2.0 | 23.03 | 14.93 | 10.0 | 10.34 | 14.22 | mheidari-all | 45.43.206.52 |
| 92.19 | vless | 183.7 | 0.6 | 23.52 | 14.98 | 8.59 | 10.34 | 14.76 | Au1rxx-base64 | 45.86.49.7 |
| 92.13 | vless | 185.0 | 1.8 | 23.5 | 14.93 | 8.6 | 10.34 | 14.76 | Au1rxx-base64 | 172.252.128.7 |
| 91.74 | vless | 240.8 | 0.5 | 22.2 | 14.98 | 10.0 | 10.34 | 14.22 | mheidari-all | 45.86.50.16 |
| 91.66 | vless | 204.0 | 2.0 | 23.05 | 14.93 | 8.58 | 10.34 | 14.76 | Au1rxx-base64 | 45.86.49.16 |
| 91.61 | vless | 207.6 | 1.1 | 22.97 | 14.96 | 8.58 | 10.34 | 14.76 | Au1rxx-base64 | 185.204.92.7 |
| 91.55 | vless | 210.9 | 0.7 | 22.9 | 14.97 | 8.58 | 10.34 | 14.76 | Au1rxx-base64 | 45.43.206.142 |
| 91.46 | vless | 198.9 | 9.7 | 23.17 | 14.64 | 8.55 | 10.34 | 14.76 | Au1rxx-base64 | 185.204.92.16 |
| 91.4 | vless | 209.0 | 6.0 | 22.94 | 14.78 | 8.58 | 10.34 | 14.76 | Au1rxx-base64 | 45.43.192.52 |
| 91.31 | vless | 254.9 | 1.4 | 21.88 | 14.95 | 10.0 | 10.34 | 14.76 | Au1rxx-base64 | 50.3.39.61 |
| 91.27 | vless | 217.6 | 4.1 | 22.74 | 14.85 | 8.58 | 10.34 | 14.76 | Au1rxx-base64 | 45.43.192.34 |
| 91.02 | vless | 200.7 | 8.9 | 23.13 | 14.67 | 8.55 | 10.34 | 14.76 | Au1rxx-base64 | 176.116.34.7 |
| 90.93 | vless | 192.3 | 2.4 | 23.33 | 14.91 | 8.59 | 10.34 | 14.76 | Au1rxx-base64 | 172.252.128.16 |
| 90.82 | vless | 197.2 | 2.0 | 23.21 | 14.93 | 8.58 | 10.34 | 14.76 | Au1rxx-base64 | 172.252.128.25 |
| 90.78 | vless | 200.6 | 0.9 | 23.13 | 14.97 | 8.58 | 10.34 | 14.76 | Au1rxx-base64 | 45.43.192.70 |
| 90.3 | vless | 254.5 | 7.3 | 21.89 | 14.73 | 8.58 | 10.34 | 14.76 | Au1rxx-base64 | 15.204.107.31 |
| 89.86 | vless | 240.6 | 24.3 | 22.21 | 14.09 | 8.46 | 10.34 | 14.76 | Au1rxx-base64 | 45.86.50.7 |
| 89.46 | vless | 205.9 | 6.4 | 23.01 | 14.76 | 8.59 | 10.34 | 14.76 | Au1rxx-base64 | 45.43.206.124 |
| 89.35 | vless | 201.6 | 10.9 | 23.11 | 14.59 | 8.55 | 10.34 | 14.76 | Au1rxx-base64 | 45.43.192.61 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.787 | 0.708 | 339 | 1995 | prefer |
| mheidari-all | 0.665 | 0.585 | 1025 | 17729 | observe |
| Surfboard-tg-mixed | 0.527 | 0.444 | 36 | 7669 | observe |
| ermaozi-get_subscribe | 0.513 | 0.727 | 11 | 589 | observe |
| SoliSpirit-all | 0.335 | 1.0 | 1 | 9337 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 5009 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1995 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4603 | observe |
| barry-far-vless | 0.255 | None | 0 | 4791 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4375 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6732 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| lorenzazy7kenyon-clash | 0.201 | None | 0 | 662 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| speed | status | 403 | 556 |
| test_one_timeout | 15.0s | - | 48 |
| 204 | TimeoutError | - | 13 |
| 204 | ProxyError | - | 6 |
| 204 | ClientOSError | - | 4 |
| speed | TimeoutError | - | 4 |
| geo | ProxyError | - | 1 |
| geo | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 15 | 10 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
