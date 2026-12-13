# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-13 04:45:46 |
| 运行耗时 | 294.5s |
| 订阅源总数 | 107 |
| 健康订阅源 | 87 |
| 原始节点 | 80192 |
| 去重后节点 | 28592 |
| TCP 可达 | 3000 |
| 真实可用 | 490 |
| Verified 输出 | 39 |
| Global 输出 | 300 |
| All 输出 | 28592 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.4 |
| geo | 1.5 |
| tcp | 85.8 |
| probe | 81.6 |
| real_test | 76.7 |
| china_check | 32.0 |
| write_verified | 0.0 |
| generate | 11.3 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 46304 |
| vmess | 17614 |
| shadowsocks | 9981 |
| trojan | 4244 |
| hysteria2 | 1620 |
| shadowsocksr | 145 |
| http | 113 |
| socks | 74 |
| anytls | 49 |
| hysteria | 25 |
| tuic | 23 |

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
| 89.07 | hysteria2 | 325.9 | 1.9 | 20.23 | 14.93 | 8.47 | 11.43 | 17.74 | Au1rxx-base64 | 172.87.24.53 |
| 88.11 | vless | 274.8 | 1.0 | 21.42 | 14.96 | 9.63 | 8.4 | 17.74 | Au1rxx-base64 | 38.145.220.193 |
| 87.83 | shadowsocks | 291.6 | 14.0 | 21.03 | 14.47 | 10.0 | 11.25 | 17.74 | Au1rxx-base64 | 45.86.51.18 |
| 87.52 | vless | 271.0 | 2.3 | 21.5 | 14.92 | 7.71 | 8.4 | 17.74 | Au1rxx-base64 | 18.144.176.31 |
| 87.32 | vless | 354.7 | 0.5 | 19.57 | 14.98 | 9.81 | 8.4 | 17.74 | Au1rxx-base64 | 38.125.120.177 |
| 86.85 | vless | 349.9 | 0.3 | 19.68 | 14.99 | 7.04 | 8.4 | 17.74 | Au1rxx-base64 | 38.128.66.32 |
| 86.18 | shadowsocks | 370.1 | 3.7 | 19.21 | 14.86 | 10.0 | 11.25 | 17.74 | Au1rxx-base64 | 38.121.43.18 |
| 86.03 | shadowsocks | 269.0 | 3.0 | 21.55 | 14.89 | 8.1 | 11.25 | 17.74 | Au1rxx-base64 | 38.128.66.32 |
| 85.51 | shadowsocks | 332.9 | 0.1 | 20.07 | 14.99 | 7.92 | 11.25 | 17.74 | Au1rxx-base64 | 193.151.163.18 |
| 85.23 | shadowsocks | 329.6 | 1.6 | 20.15 | 14.94 | 8.44 | 11.25 | 17.74 | Au1rxx-base64 | 185.215.132.18 |
| 84.25 | shadowsocks | 292.6 | 8.6 | 21.0 | 14.68 | 7.28 | 11.25 | 17.74 | Au1rxx-base64 | 172.111.38.72 |
| 84.15 | vless | 372.6 | 0.7 | 19.15 | 14.97 | 8.22 | 8.4 | 17.74 | Au1rxx-base64 | 172.235.32.253 |
| 84.09 | shadowsocks | 356.2 | 0.2 | 19.53 | 14.99 | 7.82 | 11.25 | 17.74 | Au1rxx-base64 | 38.121.43.231 |
| 83.69 | vless | 278.5 | 0.3 | 21.33 | 14.99 | 7.06 | 8.4 | 17.74 | Au1rxx-base64 | 69.48.201.136 |
| 83.62 | shadowsocks | 317.5 | 1.4 | 20.43 | 14.95 | 7.07 | 11.25 | 17.74 | Au1rxx-base64 | 173.244.56.9 |
| 83.53 | shadowsocks | 364.8 | 2.0 | 19.33 | 14.93 | 7.28 | 11.25 | 17.74 | Au1rxx-base64 | 38.121.43.225 |
| 83.38 | shadowsocks | 318.7 | 0.8 | 20.4 | 14.97 | 10.0 | 11.25 | 17.74 | Au1rxx-base64 | 95.215.201.18 |
| 83.32 | vless | 390.0 | 4.1 | 18.75 | 14.85 | 10.0 | 8.4 | 17.74 | Au1rxx-base64 | 142.111.17.243 |
| 83.15 | vless | 376.7 | 3.9 | 19.06 | 14.85 | 8.31 | 8.4 | 17.74 | Au1rxx-base64 | 172.236.241.130 |
| 83.01 | shadowsocks | 346.9 | 4.6 | 19.75 | 14.83 | 8.26 | 11.25 | 17.74 | Au1rxx-base64 | 169.197.142.68 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.972 | 1.0 | 21 | 390 | prefer |
| Au1rxx-base64 | 0.919 | 0.854 | 343 | 1665 | prefer |
| Surfboard-tg-mixed | 0.875 | 0.799 | 174 | 8322 | prefer |
| mheidari-all | 0.784 | 0.712 | 52 | 15107 | prefer |
| tg-LonUp_M | 0.318 | 1.0 | 2 | 165 | observe |
| ermaozi-get_subscribe | 0.269 | 1.0 | 1 | 346 | observe |
| xiaoji235-airport-v2ray-all | 0.259 | 0.333 | 3 | 6752 | observe |
| Pawdroid | 0.256 | 1.0 | 1 | 13 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4969 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3997 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12896 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5388 | observe |
| barry-far-vless | 0.255 | None | 0 | 5602 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4470 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 75 |
| speed | TimeoutError | - | 10 |
| cn-block | TimeoutError | - | 3 |
| 204 | TimeoutError | - | 3 |
| geo | ClientOSError | - | 2 |
| speed | ClientOSError | - | 2 |
| geo | TimeoutError | - | 2 |
| 204 | ClientOSError | - | 2 |
| cn-block | ClientOSError | - | 1 |
| 204 | ProxyError | - | 1 |
| cn-block | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 35 | 39 | - |
| global | False | 174 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
