# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-08 02:23:06 |
| 运行耗时 | 311.0s |
| 订阅源总数 | 107 |
| 健康订阅源 | 85 |
| 原始节点 | 79120 |
| 去重后节点 | 28396 |
| TCP 可达 | 3000 |
| 真实可用 | 439 |
| Verified 输出 | 54 |
| Global 输出 | 300 |
| All 输出 | 28396 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.6 |
| geo | 1.5 |
| tcp | 80.1 |
| probe | 97.2 |
| real_test | 78.3 |
| china_check | 32.2 |
| write_verified | 0.0 |
| generate | 15.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45606 |
| vmess | 17107 |
| shadowsocks | 9862 |
| trojan | 4267 |
| hysteria2 | 1752 |
| http | 181 |
| shadowsocksr | 144 |
| anytls | 75 |
| socks | 74 |
| hysteria | 33 |
| tuic | 19 |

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
| 91.97 | shadowsocks | 234.5 | 5.5 | 22.35 | 14.79 | 9.69 | 12.02 | 17.62 | Au1rxx-base64 | 45.86.51.18 |
| 91.24 | shadowsocks | 228.8 | 2.0 | 22.48 | 14.93 | 8.69 | 12.02 | 17.62 | Au1rxx-base64 | 185.230.230.18 |
| 91.2 | shadowsocks | 260.5 | 1.6 | 21.75 | 14.94 | 8.87 | 12.02 | 17.62 | Au1rxx-base64 | 38.99.82.34 |
| 90.88 | shadowsocks | 300.3 | 2.5 | 20.83 | 14.91 | 10.0 | 12.02 | 17.62 | Au1rxx-base64 | 38.107.226.140 |
| 90.69 | shadowsocks | 251.3 | 2.6 | 21.96 | 14.9 | 8.69 | 12.02 | 17.62 | Au1rxx-base64 | 149.40.57.135 |
| 90.53 | shadowsocks | 249.0 | 7.7 | 22.01 | 14.71 | 8.67 | 12.02 | 17.62 | Au1rxx-base64 | 193.151.163.18 |
| 90.44 | vless | 351.4 | 1.5 | 19.64 | 14.94 | 10.0 | 8.24 | 17.62 | Au1rxx-base64 | 169.40.42.229 |
| 90.4 | shadowsocks | 316.8 | 5.2 | 20.45 | 14.81 | 10.0 | 12.02 | 17.62 | Au1rxx-base64 | 149.40.57.134 |
| 90.03 | vless | 349.7 | 0.2 | 19.68 | 14.99 | 9.5 | 8.24 | 17.62 | Au1rxx-base64 | 149.40.57.135 |
| 90.02 | shadowsocks | 298.5 | 4.7 | 20.87 | 14.82 | 9.41 | 12.02 | 17.62 | Au1rxx-base64 | 38.91.107.57 |
| 89.6 | vless | 284.2 | 40.3 | 21.2 | 13.49 | 9.64 | 8.24 | 17.62 | Au1rxx-base64 | 169.40.42.163 |
| 89.22 | hysteria2 | 383.6 | 8.7 | 18.9 | 14.67 | 8.96 | 14.0 | 17.62 | Au1rxx-base64 | 172.87.24.53 |
| 89.09 | vless | 387.1 | 6.2 | 18.82 | 14.77 | 9.64 | 8.24 | 17.62 | Au1rxx-base64 | 169.40.42.74 |
| 88.69 | shadowsocks | 349.2 | 3.1 | 19.69 | 14.89 | 8.47 | 12.02 | 17.62 | Au1rxx-base64 | 108.181.133.138 |
| 88.59 | shadowsocks | 304.3 | 25.2 | 20.73 | 14.06 | 8.66 | 12.02 | 17.62 | Au1rxx-base64 | 138.197.89.234 |
| 88.45 | shadowsocks | 393.5 | 9.5 | 18.67 | 14.64 | 10.0 | 12.02 | 17.62 | Au1rxx-base64 | 15.204.247.244 |
| 88.44 | shadowsocks | 378.7 | 4.1 | 19.01 | 14.85 | 9.83 | 12.02 | 17.62 | Au1rxx-base64 | 162.251.62.31 |
| 88.43 | vless | 335.9 | 1.9 | 20.0 | 14.93 | 9.64 | 8.24 | 17.62 | Au1rxx-base64 | 169.40.42.231 |
| 88.32 | shadowsocks | 348.2 | 2.4 | 19.72 | 14.91 | 8.55 | 12.02 | 17.62 | Au1rxx-base64 | 216.106.178.169 |
| 88.12 | http | 282.8 | 0.9 | 21.23 | 14.97 | 0.0 | 14.56 | 19.86 | ermaozi | 172.64.68.89 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.909 | 0.843 | 249 | 1716 | prefer |
| mheidari-all | 0.6 | 0.52 | 396 | 15198 | observe |
| ermaozi | 0.554 | 0.538 | 39 | 446 | observe |
| Surfboard-tg-mixed | 0.373 | 0.6 | 5 | 8395 | observe |
| SoliSpirit-all | 0.335 | 1.0 | 1 | 12161 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4750 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3999 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5364 | observe |
| barry-far-vless | 0.255 | None | 0 | 5572 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4473 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.244 | None | 0 | 1716 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| xiaoji235-airport-v2ray-all | 0.207 | 0.0 | 1 | 6752 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 98 |
| speed | ClientOSError | - | 77 |
| speed | status | 403 | 43 |
| geo | ClientOSError | - | 14 |
| cn-block | ClientOSError | - | 6 |
| 204 | ProxyError | - | 5 |
| geo | ProxyError | - | 3 |
| speed | TimeoutError | - | 2 |
| 204 | TimeoutError | - | 1 |
| 204 | ClientOSError | - | 1 |
| 204 | ServerDisconnectedError | - | 1 |
| cn-block | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 86 | 54 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
