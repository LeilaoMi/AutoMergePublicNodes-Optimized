# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-04 08:07:36 |
| 运行耗时 | 309.7s |
| 订阅源总数 | 107 |
| 健康订阅源 | 84 |
| 原始节点 | 78085 |
| 去重后节点 | 27910 |
| TCP 可达 | 3000 |
| 真实可用 | 406 |
| Verified 输出 | 41 |
| Global 输出 | 300 |
| All 输出 | 27910 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.3 |
| geo | 1.2 |
| tcp | 81.2 |
| probe | 101.4 |
| real_test | 80.6 |
| china_check | 24.1 |
| write_verified | 0.0 |
| generate | 14.9 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45457 |
| vmess | 16580 |
| shadowsocks | 9433 |
| trojan | 4047 |
| hysteria2 | 2092 |
| http | 175 |
| shadowsocksr | 146 |
| socks | 59 |
| anytls | 45 |
| hysteria | 33 |
| tuic | 18 |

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
| 93.8 | vless | 367.9 | 0.4 | 19.26 | 14.98 | 10.0 | 10.64 | 18.92 | Au1rxx-base64 | 185.95.231.156 |
| 93.54 | shadowsocks | 240.2 | 4.0 | 22.22 | 14.85 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 185.230.230.18 |
| 93.52 | shadowsocks | 260.8 | 5.2 | 21.74 | 14.81 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 108.181.133.138 |
| 93.26 | shadowsocks | 247.8 | 6.8 | 22.04 | 14.75 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 38.128.66.32 |
| 93.14 | shadowsocks | 250.6 | 8.3 | 21.98 | 14.69 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 193.151.163.18 |
| 93.12 | shadowsocks | 249.3 | 9.6 | 22.01 | 14.64 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 38.64.138.135 |
| 93.11 | shadowsocks | 269.0 | 10.8 | 21.55 | 14.59 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 38.99.82.34 |
| 93.03 | vless | 268.2 | 1.5 | 21.57 | 14.94 | 9.96 | 10.64 | 18.92 | Au1rxx-base64 | 38.128.66.32 |
| 92.78 | vless | 323.9 | 1.3 | 20.28 | 14.95 | 10.0 | 10.64 | 18.92 | Au1rxx-base64 | 169.40.42.35 |
| 92.68 | vless | 287.4 | 0.2 | 21.13 | 14.99 | 10.0 | 10.64 | 18.92 | Au1rxx-base64 | 2.24.124.64 |
| 92.45 | shadowsocks | 290.6 | 1.8 | 21.05 | 14.93 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 193.151.160.9 |
| 92.42 | shadowsocks | 292.3 | 1.5 | 21.01 | 14.94 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 38.91.107.57 |
| 92.42 | shadowsocks | 294.2 | 0.4 | 20.97 | 14.98 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 169.197.140.247 |
| 92.11 | vless | 369.0 | 1.5 | 19.24 | 14.94 | 10.0 | 10.64 | 18.92 | Au1rxx-base64 | 169.40.42.89 |
| 91.6 | vless | 353.0 | 1.4 | 19.61 | 14.95 | 10.0 | 10.64 | 18.92 | Au1rxx-base64 | 38.91.101.135 |
| 91.24 | shadowsocks | 331.2 | 9.0 | 20.11 | 14.66 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 149.40.57.138 |
| 91.14 | shadowsocks | 345.9 | 2.7 | 19.77 | 14.9 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 172.111.38.72 |
| 91.02 | shadowsocks | 340.5 | 9.1 | 19.89 | 14.66 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 67.220.73.178 |
| 90.59 | shadowsocks | 293.2 | 10.1 | 20.99 | 14.62 | 10.0 | 12.05 | 18.92 | Au1rxx-base64 | 67.220.73.247 |
| 90.05 | vless | 353.9 | 2.5 | 19.59 | 14.9 | 10.0 | 10.64 | 18.92 | Au1rxx-base64 | 38.91.101.196 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.936 | 0.87 | 247 | 1705 | prefer |
| ermaozi | 0.931 | 0.932 | 44 | 460 | prefer |
| Surfboard-tg-mixed | 0.759 | 0.682 | 157 | 8051 | prefer |
| mheidari-all | 0.564 | 0.484 | 91 | 14788 | observe |
| roosterkid-openproxylist-v2ray | 0.315 | 1.0 | 2 | 105 | observe |
| xiaoji235-airport-v2ray-all | 0.287 | 0.5 | 2 | 6752 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4685 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 11986 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5477 | observe |
| barry-far-vless | 0.255 | None | 0 | 5695 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4457 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.243 | None | 0 | 1705 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 96 |
| 204 | TimeoutError | - | 7 |
| speed | ClientOSError | - | 6 |
| 204 | ClientOSError | - | 5 |
| cn-block | ClientOSError | - | 5 |
| cn-block | ProxyError | - | 4 |
| speed | TimeoutError | - | 3 |
| 204 | ProxyError | - | 2 |
| geo | ProxyError | - | 2 |
| cn-block | TimeoutError | - | 2 |
| geo | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 30 | 41 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
