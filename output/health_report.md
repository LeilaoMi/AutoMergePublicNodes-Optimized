# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-12 15:34:23 |
| 运行耗时 | 263.8s |
| 订阅源总数 | 107 |
| 健康订阅源 | 87 |
| 原始节点 | 79119 |
| 去重后节点 | 28348 |
| TCP 可达 | 3000 |
| 真实可用 | 173 |
| Verified 输出 | 35 |
| Global 输出 | 174 |
| All 输出 | 28348 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.3 |
| geo | 1.4 |
| tcp | 85.7 |
| probe | 78.9 |
| real_test | 59.5 |
| china_check | 21.5 |
| write_verified | 0.0 |
| generate | 11.4 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45797 |
| vmess | 17501 |
| shadowsocks | 9912 |
| trojan | 4000 |
| hysteria2 | 1516 |
| shadowsocksr | 148 |
| http | 91 |
| socks | 66 |
| anytls | 49 |
| hysteria | 23 |
| tuic | 16 |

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
| 94.34 | vless | 251.6 | 1.8 | 21.95 | 14.93 | 10.0 | 10.47 | 17.96 | Au1rxx-base64 | 18.144.176.31 |
| 92.22 | vless | 280.3 | 1.0 | 21.29 | 14.96 | 10.0 | 10.47 | 17.96 | Au1rxx-base64 | 172.235.32.253 |
| 91.02 | shadowsocks | 221.0 | 0.8 | 22.66 | 14.97 | 8.63 | 11.6 | 17.96 | Au1rxx-base64 | 169.197.142.68 |
| 90.93 | vless | 340.4 | 2.5 | 19.9 | 14.9 | 10.0 | 10.47 | 17.96 | Au1rxx-base64 | 172.235.51.71 |
| 89.82 | vless | 385.9 | 1.3 | 18.85 | 14.95 | 10.0 | 10.47 | 17.96 | Au1rxx-base64 | 38.145.220.193 |
| 89.43 | vless | 282.7 | 1.0 | 21.23 | 14.96 | 9.37 | 10.47 | 17.96 | Au1rxx-base64 | 172.235.50.209 |
| 88.87 | shadowsocks | 251.7 | 0.7 | 21.95 | 14.97 | 8.59 | 11.6 | 17.96 | Au1rxx-base64 | 108.181.9.202 |
| 88.84 | hysteria2 | 316.4 | 3.0 | 20.45 | 14.89 | 10.0 | 11.43 | 17.96 | Au1rxx-base64 | 172.87.24.53 |
| 87.04 | http | 192.8 | 2.9 | 23.32 | 14.89 | 0.0 | 14.21 | 17.12 | zhangkai | 172.64.69.89 |
| 86.68 | shadowsocks | 266.0 | 1.0 | 21.62 | 14.96 | 10.0 | 11.6 | 17.96 | Au1rxx-base64 | 95.215.201.18 |
| 86.1 | vless | 332.3 | 0.8 | 20.09 | 14.97 | 9.81 | 10.47 | 17.96 | Au1rxx-base64 | 158.101.151.157 |
| 85.38 | vless | 347.6 | 10.6 | 19.73 | 14.6 | 9.92 | 10.47 | 17.96 | Au1rxx-base64 | 23.175.24.78 |
| 85.11 | vless | 344.2 | 3.4 | 19.81 | 14.87 | 9.9 | 10.47 | 17.96 | Au1rxx-base64 | 38.128.66.32 |
| 84.92 | vless | 384.7 | 1.1 | 18.87 | 14.96 | 9.93 | 10.47 | 17.96 | Au1rxx-base64 | 23.175.24.62 |
| 84.45 | vless | 346.4 | 1.0 | 19.76 | 14.96 | 8.59 | 10.47 | 17.96 | Au1rxx-base64 | 103.137.215.121 |
| 84.24 | shadowsocks | 266.3 | 1.0 | 21.61 | 14.96 | 7.61 | 11.6 | 17.96 | Au1rxx-base64 | 38.143.66.146 |
| 84.17 | vless | 425.2 | 0.7 | 17.94 | 14.97 | 9.78 | 10.47 | 17.96 | Au1rxx-base64 | 38.121.43.108 |
| 83.99 | vless | 363.6 | 19.7 | 19.36 | 14.26 | 9.37 | 10.47 | 17.96 | Au1rxx-base64 | 139.162.91.137 |
| 83.49 | vless | 364.1 | 8.7 | 19.35 | 14.67 | 9.81 | 10.47 | 17.96 | Au1rxx-base64 | 172.105.197.24 |
| 83.43 | vless | 378.4 | 3.0 | 19.02 | 14.89 | 8.5 | 10.47 | 17.96 | Au1rxx-base64 | 139.162.91.247 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.887 | 0.823 | 113 | 1748 | prefer |
| zhangkai | 0.856 | 1.0 | 17 | 27 | prefer |
| Surfboard-tg-mixed | 0.671 | 0.6 | 20 | 8258 | observe |
| mheidari-all | 0.551 | 0.47 | 100 | 14632 | observe |
| ermaozi-get_subscribe | 0.372 | 1.0 | 3 | 341 | observe |
| tg-LonUp_M | 0.261 | 1.0 | 1 | 161 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4969 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3999 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12677 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5317 | observe |
| barry-far-vless | 0.255 | None | 0 | 5538 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4470 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6752 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.245 | None | 0 | 1748 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 46 |
| speed | TimeoutError | - | 11 |
| 204 | TimeoutError | - | 10 |
| cn-block | ClientOSError | - | 3 |
| 204 | ProxyError | - | 3 |
| 204 | ClientOSError | - | 3 |
| geo | ClientOSError | - | 2 |
| cn-block | ProxyError | - | 2 |
| speed | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 36 | 35 | - |
| global | False | 300 | 174 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
