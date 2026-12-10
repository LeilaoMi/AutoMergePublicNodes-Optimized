# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-10 03:26:08 |
| 运行耗时 | 311.2s |
| 订阅源总数 | 107 |
| 健康订阅源 | 87 |
| 原始节点 | 79509 |
| 去重后节点 | 28777 |
| TCP 可达 | 3000 |
| 真实可用 | 589 |
| Verified 输出 | 47 |
| Global 输出 | 300 |
| All 输出 | 28777 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 7.1 |
| geo | 1.6 |
| tcp | 82.0 |
| probe | 98.8 |
| real_test | 83.3 |
| china_check | 22.0 |
| write_verified | 0.0 |
| generate | 16.3 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 46067 |
| vmess | 17164 |
| shadowsocks | 9862 |
| trojan | 4217 |
| hysteria2 | 1774 |
| shadowsocksr | 143 |
| http | 117 |
| socks | 84 |
| anytls | 43 |
| hysteria | 22 |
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
| 93.25 | hysteria2 | 330.3 | 5.3 | 20.13 | 14.8 | 9.7 | 13.5 | 18.4 | Au1rxx-base64 | 172.87.24.53 |
| 92.05 | vless | 309.5 | 0.5 | 20.61 | 14.98 | 10.0 | 10.06 | 18.4 | Au1rxx-base64 | 154.40.137.87 |
| 91.11 | vless | 298.4 | 1.6 | 20.87 | 14.94 | 9.36 | 10.06 | 18.4 | Au1rxx-base64 | 38.91.101.196 |
| 90.4 | vless | 321.5 | 19.3 | 20.34 | 14.27 | 9.82 | 10.06 | 18.4 | Au1rxx-base64 | 149.40.57.135 |
| 90.29 | shadowsocks | 318.0 | 8.1 | 20.42 | 14.7 | 10.0 | 11.27 | 18.4 | Au1rxx-base64 | 185.230.230.18 |
| 89.61 | vless | 393.8 | 14.5 | 18.66 | 14.46 | 9.35 | 10.06 | 18.4 | Au1rxx-base64 | 38.125.120.177 |
| 89.61 | vless | 410.2 | 0.3 | 18.28 | 14.99 | 8.77 | 10.06 | 18.4 | Au1rxx-base64 | 159.89.87.21 |
| 89.32 | shadowsocks | 325.9 | 3.8 | 20.23 | 14.86 | 9.06 | 11.27 | 18.4 | Au1rxx-base64 | 172.111.38.72 |
| 89.22 | shadowsocks | 334.1 | 5.7 | 20.04 | 14.79 | 9.22 | 11.27 | 18.4 | Au1rxx-base64 | 216.106.178.169 |
| 88.86 | vless | 317.2 | 1.8 | 20.44 | 14.93 | 9.73 | 10.06 | 18.4 | Au1rxx-base64 | 18.144.176.31 |
| 88.28 | vless | 500.2 | 28.7 | 16.2 | 13.92 | 10.0 | 10.06 | 18.4 | Au1rxx-base64 | 185.95.231.156 |
| 88.19 | shadowsocks | 340.0 | 1.6 | 19.91 | 14.94 | 8.11 | 11.27 | 18.4 | Au1rxx-base64 | 67.220.73.247 |
| 87.99 | shadowsocks | 388.0 | 1.1 | 18.8 | 14.96 | 9.06 | 11.27 | 18.4 | Au1rxx-base64 | 38.107.226.140 |
| 87.53 | shadowsocks | 271.2 | 9.6 | 21.5 | 14.64 | 10.0 | 11.27 | 18.4 | Au1rxx-base64 | 108.181.88.2 |
| 87.43 | shadowsocks | 435.9 | 11.4 | 17.69 | 14.57 | 10.0 | 11.27 | 18.4 | Au1rxx-base64 | 15.204.246.111 |
| 87.38 | hysteria2 | 269.0 | 8.3 | 21.55 | 14.69 | 7.61 | 13.5 | 18.4 | Au1rxx-base64 | 64.83.0.161 |
| 87.33 | vless | 399.2 | 1.7 | 18.54 | 14.94 | 10.0 | 10.06 | 18.4 | Au1rxx-base64 | 192.255.149.219 |
| 87.29 | vless | 374.5 | 6.6 | 19.11 | 14.75 | 9.71 | 10.06 | 18.4 | Au1rxx-base64 | 172.235.32.253 |
| 87.01 | shadowsocks | 335.7 | 4.5 | 20.01 | 14.83 | 10.0 | 11.27 | 18.4 | Au1rxx-base64 | 38.128.66.32 |
| 86.73 | shadowsocks | 312.7 | 5.5 | 20.54 | 14.79 | 9.23 | 11.27 | 18.4 | Au1rxx-base64 | 38.64.138.135 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.97 | 0.905 | 304 | 1689 | prefer |
| ermaozi | 0.97 | 1.0 | 20 | 386 | prefer |
| Surfboard-tg-mixed | 0.901 | 0.823 | 299 | 8288 | prefer |
| mheidari-all | 0.617 | 0.538 | 93 | 15585 | observe |
| tg-oneclickvpnkeys | 0.315 | 1.0 | 2 | 96 | observe |
| peasoft-NoMoreWalls | 0.258 | 1.0 | 1 | 86 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4772 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3997 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12417 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5358 | observe |
| barry-far-vless | 0.255 | None | 0 | 5533 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4427 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.243 | None | 0 | 1689 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 62 |
| speed | ClientOSError | - | 46 |
| speed | TimeoutError | - | 6 |
| cn-block | ClientOSError | - | 3 |
| geo | ClientOSError | - | 2 |
| cn-block | TimeoutError | - | 2 |
| 204 | ProxyError | - | 2 |
| geo | ProxyError | - | 2 |
| 204 | ClientOSError | - | 1 |
| cn-block | ProxyError | - | 1 |
| 204 | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 60 | 47 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
