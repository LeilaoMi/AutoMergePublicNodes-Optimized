# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-03 07:53:49 |
| 运行耗时 | 292.4s |
| 订阅源总数 | 107 |
| 健康订阅源 | 85 |
| 原始节点 | 78528 |
| 去重后节点 | 28025 |
| TCP 可达 | 3000 |
| 真实可用 | 496 |
| Verified 输出 | 30 |
| Global 输出 | 300 |
| All 输出 | 28025 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 4.8 |
| geo | 1.4 |
| tcp | 83.3 |
| probe | 82.6 |
| real_test | 85.1 |
| china_check | 23.2 |
| write_verified | 0.1 |
| generate | 11.9 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45982 |
| vmess | 16320 |
| shadowsocks | 9630 |
| trojan | 4106 |
| hysteria2 | 2035 |
| http | 158 |
| shadowsocksr | 144 |
| socks | 67 |
| anytls | 38 |
| hysteria | 33 |
| tuic | 15 |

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
| 97.25 | vless | 289.0 | 1.4 | 21.09 | 14.95 | 8.78 | 12.57 | 19.86 | Au1rxx-base64 | 167.17.69.171 |
| 96.91 | vless | 320.5 | 1.6 | 20.36 | 14.94 | 9.62 | 12.57 | 19.86 | Au1rxx-base64 | 169.40.42.74 |
| 96.09 | vless | 371.3 | 3.8 | 19.18 | 14.86 | 9.62 | 12.57 | 19.86 | Au1rxx-base64 | 169.40.42.229 |
| 95.75 | vless | 371.6 | 0.2 | 19.18 | 14.99 | 9.62 | 12.57 | 19.86 | Au1rxx-base64 | 169.40.42.231 |
| 95.68 | vless | 386.8 | 0.1 | 18.82 | 15.0 | 9.43 | 12.57 | 19.86 | Au1rxx-base64 | 169.40.42.202 |
| 95.54 | shadowsocks | 245.9 | 2.8 | 22.09 | 14.9 | 10.0 | 13.19 | 19.86 | Au1rxx-base64 | 185.230.230.18 |
| 95.46 | shadowsocks | 251.3 | 0.6 | 21.96 | 14.98 | 9.97 | 13.19 | 19.86 | Au1rxx-base64 | 38.128.66.32 |
| 95.44 | shadowsocks | 252.0 | 1.4 | 21.94 | 14.95 | 10.0 | 13.19 | 19.86 | Au1rxx-base64 | 193.151.163.18 |
| 95.42 | vless | 370.3 | 1.6 | 19.2 | 14.94 | 9.4 | 12.57 | 19.86 | Au1rxx-base64 | 169.40.42.35 |
| 95.37 | shadowsocks | 265.2 | 8.4 | 21.64 | 14.68 | 10.0 | 13.19 | 19.86 | Au1rxx-base64 | 108.181.133.138 |
| 95.32 | vless | 360.8 | 2.6 | 19.43 | 14.9 | 9.4 | 12.57 | 19.86 | Au1rxx-base64 | 169.40.42.168 |
| 95.29 | shadowsocks | 242.2 | 1.8 | 22.17 | 14.93 | 9.14 | 13.19 | 19.86 | Au1rxx-base64 | 37.19.198.236 |
| 95.28 | shadowsocks | 236.5 | 1.8 | 22.3 | 14.93 | 10.0 | 13.19 | 19.86 | Au1rxx-base64 | 37.19.198.160 |
| 95.11 | shadowsocks | 251.7 | 0.8 | 21.95 | 14.97 | 9.14 | 13.19 | 19.86 | Au1rxx-base64 | 37.19.198.243 |
| 95.02 | shadowsocks | 263.5 | 5.6 | 21.68 | 14.79 | 10.0 | 13.19 | 19.86 | Au1rxx-base64 | 200.102.179.179 |
| 94.95 | vless | 386.6 | 0.7 | 18.83 | 14.97 | 9.43 | 12.57 | 19.86 | Au1rxx-base64 | 169.40.42.163 |
| 94.61 | shadowsocks | 251.7 | 2.2 | 21.95 | 14.92 | 9.19 | 13.19 | 19.86 | Au1rxx-base64 | 172.111.38.72 |
| 94.35 | vless | 372.7 | 1.3 | 19.15 | 14.95 | 9.62 | 12.57 | 19.86 | Au1rxx-base64 | 169.40.42.89 |
| 93.73 | vless | 394.9 | 0.3 | 18.64 | 14.99 | 8.91 | 12.57 | 19.86 | Au1rxx-base64 | 45.144.112.55 |
| 93.58 | shadowsocks | 291.2 | 0.4 | 21.04 | 14.98 | 9.3 | 13.19 | 19.86 | Au1rxx-base64 | 169.197.140.247 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.999 | 1.0 | 45 | 506 | prefer |
| Au1rxx-base64 | 0.946 | 0.878 | 279 | 1752 | prefer |
| Surfboard-tg-mixed | 0.836 | 0.759 | 195 | 8004 | prefer |
| mheidari-all | 0.596 | 0.517 | 120 | 14961 | observe |
| ninja-vless | 0.327 | 1.0 | 1 | 1791 | observe |
| tg-V2SayFree | 0.269 | 0.667 | 3 | 21 | observe |
| xiaoji235-airport-v2ray-all | 0.259 | 0.333 | 3 | 6752 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4718 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 11781 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5494 | observe |
| barry-far-vless | 0.255 | None | 0 | 5767 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4461 | observe |
| Au1rxx-clash | 0.245 | None | 0 | 1752 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 96 |
| speed | ClientOSError | - | 11 |
| speed | TimeoutError | - | 7 |
| cn-block | ClientOSError | - | 6 |
| 204 | TimeoutError | - | 6 |
| 204 | ClientOSError | - | 5 |
| 204 | ProxyError | - | 5 |
| geo | ClientOSError | - | 4 |
| cn-block | TimeoutError | - | 1 |
| geo | ProxyError | - | 1 |
| speed | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 47 | 30 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
