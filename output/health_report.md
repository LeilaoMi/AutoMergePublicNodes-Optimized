# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-14 14:35:49 |
| 运行耗时 | 316.3s |
| 订阅源总数 | 107 |
| 健康订阅源 | 87 |
| 原始节点 | 80204 |
| 去重后节点 | 28555 |
| TCP 可达 | 3000 |
| 真实可用 | 426 |
| Verified 输出 | 59 |
| Global 输出 | 300 |
| All 输出 | 28555 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 7.6 |
| geo | 1.5 |
| tcp | 85.0 |
| probe | 101.1 |
| real_test | 80.7 |
| china_check | 24.4 |
| write_verified | 0.0 |
| generate | 15.9 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 46502 |
| vmess | 17442 |
| shadowsocks | 9963 |
| trojan | 4251 |
| hysteria2 | 1610 |
| shadowsocksr | 153 |
| http | 117 |
| socks | 58 |
| anytls | 53 |
| hysteria | 30 |
| tuic | 25 |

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
| 94.33 | vless | 253.7 | 0.8 | 21.91 | 14.97 | 8.16 | 11.15 | 18.14 | Au1rxx-base64 | 38.91.101.135 |
| 91.07 | shadowsocks | 243.7 | 24.3 | 22.14 | 14.09 | 8.64 | 12.56 | 18.14 | Au1rxx-base64 | 45.86.51.18 |
| 89.93 | vless | 455.5 | 12.9 | 17.23 | 14.52 | 10.0 | 11.15 | 18.14 | Au1rxx-base64 | 149.40.57.135 |
| 89.37 | shadowsocks | 298.9 | 4.7 | 20.86 | 14.82 | 8.37 | 12.56 | 18.14 | Au1rxx-base64 | 193.151.160.9 |
| 89.23 | shadowsocks | 309.0 | 7.6 | 20.62 | 14.72 | 8.65 | 12.56 | 18.14 | Au1rxx-base64 | 108.181.133.138 |
| 89.16 | shadowsocks | 321.1 | 1.6 | 20.35 | 14.94 | 7.67 | 12.56 | 18.14 | Au1rxx-base64 | 172.111.38.72 |
| 88.93 | vless | 361.0 | 2.1 | 19.42 | 14.92 | 10.0 | 11.15 | 18.14 | Au1rxx-base64 | 38.83.114.83 |
| 88.85 | vless | 323.8 | 0.9 | 20.28 | 14.97 | 8.81 | 11.15 | 18.14 | Au1rxx-base64 | 74.208.55.79 |
| 88.66 | shadowsocks | 243.6 | 5.2 | 22.14 | 14.8 | 5.52 | 12.56 | 18.14 | Au1rxx-base64 | 138.197.89.234 |
| 88.45 | vless | 342.9 | 0.2 | 19.84 | 14.99 | 10.0 | 11.15 | 18.14 | Au1rxx-base64 | 38.145.220.193 |
| 88.32 | vless | 589.0 | 2.9 | 14.14 | 14.89 | 10.0 | 11.15 | 18.14 | Au1rxx-base64 | 38.125.120.177 |
| 87.71 | shadowsocks | 418.3 | 5.9 | 18.09 | 14.78 | 8.64 | 12.56 | 18.14 | Au1rxx-base64 | 15.204.247.244 |
| 87.56 | shadowsocks | 243.0 | 6.6 | 22.15 | 14.75 | 4.46 | 12.56 | 18.14 | Au1rxx-base64 | 193.151.163.18 |
| 87.41 | vless | 353.0 | 0.4 | 19.61 | 14.98 | 6.43 | 11.15 | 18.14 | Au1rxx-base64 | 38.128.66.32 |
| 87.32 | vless | 346.1 | 0.0 | 19.77 | 15.0 | 7.89 | 11.15 | 18.14 | Au1rxx-base64 | 38.121.43.108 |
| 87.12 | hysteria2 | 346.0 | 2.1 | 19.77 | 14.92 | 8.54 | 12.63 | 18.14 | Au1rxx-base64 | 172.87.24.53 |
| 86.99 | shadowsocks | 233.9 | 0.2 | 22.36 | 14.99 | 3.44 | 12.56 | 18.14 | Au1rxx-base64 | 38.107.226.140 |
| 86.99 | http | 302.3 | 0.4 | 20.78 | 14.99 | 0.0 | 14.32 | 19.4 | ermaozi | 172.64.68.89 |
| 86.9 | http | 306.4 | 0.4 | 20.69 | 14.99 | 0.0 | 14.32 | 19.4 | ermaozi | 172.64.69.89 |
| 86.56 | vless | 369.7 | 6.1 | 19.22 | 14.77 | 8.88 | 11.15 | 18.14 | Au1rxx-base64 | 18.144.176.31 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.972 | 1.0 | 21 | 378 | prefer |
| Au1rxx-base64 | 0.905 | 0.84 | 293 | 1705 | prefer |
| Surfboard-tg-mixed | 0.774 | 0.696 | 194 | 8265 | prefer |
| mheidari-all | 0.648 | 0.571 | 35 | 15058 | observe |
| SoliSpirit-all | 0.335 | 1.0 | 1 | 13184 | observe |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6752 | observe |
| ermaozi-get_subscribe | 0.281 | 0.667 | 3 | 323 | observe |
| tg-LonUp_M | 0.262 | 1.0 | 1 | 165 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4818 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3999 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5328 | observe |
| barry-far-vless | 0.255 | None | 0 | 5521 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4517 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.243 | None | 0 | 1705 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 69 |
| 204 | TimeoutError | - | 16 |
| 204 | ProxyError | - | 9 |
| cn-block | ClientOSError | - | 6 |
| cn-block | TimeoutError | - | 5 |
| speed | TimeoutError | - | 5 |
| speed | ClientOSError | - | 4 |
| 204 | ClientOSError | - | 4 |
| geo | TimeoutError | - | 3 |
| geo | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 44 | 59 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
