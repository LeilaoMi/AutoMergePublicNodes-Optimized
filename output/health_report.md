# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-17 13:33:39 |
| 运行耗时 | 281.8s |
| 订阅源总数 | 87 |
| 健康订阅源 | 86 |
| 原始节点 | 80021 |
| 去重后节点 | 28390 |
| TCP 可达 | 3000 |
| 真实可用 | 660 |
| Verified 输出 | 70 |
| Global 输出 | 300 |
| All 输出 | 28390 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 9.6 |
| geo | 1.5 |
| tcp | 60.7 |
| probe | 88.8 |
| real_test | 86.8 |
| china_check | 22.8 |
| write_verified | 0.0 |
| generate | 11.6 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42676 |
| vmess | 20781 |
| shadowsocks | 10799 |
| trojan | 4036 |
| hysteria2 | 1311 |
| shadowsocksr | 141 |
| http | 127 |
| socks | 69 |
| anytls | 33 |
| tuic | 26 |
| hysteria | 22 |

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
| 99.1 | vless | 198.2 | 3.6 | 23.19 | 14.87 | 10.0 | 13.04 | 20.0 | Au1rxx-base64 | 20.94.203.228 |
| 97.7 | vless | 274.8 | 1.1 | 21.42 | 14.96 | 10.0 | 13.04 | 20.0 | Au1rxx-base64 | 176.126.194.7 |
| 97.17 | vless | 263.8 | 0.2 | 21.67 | 14.99 | 10.0 | 13.04 | 20.0 | Au1rxx-base64 | 38.76.150.25 |
| 95.99 | vless | 378.1 | 1.4 | 19.03 | 14.95 | 10.0 | 13.04 | 20.0 | Au1rxx-base64 | 173.249.207.201 |
| 95.83 | vless | 346.9 | 1.7 | 19.75 | 14.94 | 10.0 | 13.04 | 20.0 | Au1rxx-base64 | 169.197.142.126 |
| 95.16 | vless | 352.5 | 9.2 | 19.62 | 14.65 | 10.0 | 13.04 | 20.0 | Au1rxx-base64 | 23.238.110.6 |
| 94.92 | vless | 309.4 | 0.3 | 20.62 | 14.99 | 10.0 | 13.04 | 20.0 | Au1rxx-base64 | 50.3.39.43 |
| 94.77 | vless | 337.7 | 2.0 | 19.96 | 14.92 | 8.91 | 13.04 | 20.0 | Au1rxx-base64 | 172.235.50.209 |
| 94.32 | vless | 335.3 | 0.6 | 20.02 | 14.98 | 10.0 | 13.04 | 20.0 | Au1rxx-base64 | 185.215.133.16 |
| 94.03 | shadowsocks | 224.4 | 8.5 | 22.58 | 14.68 | 10.0 | 13.27 | 20.0 | Au1rxx-base64 | 167.88.61.61 |
| 93.54 | shadowsocks | 233.4 | 6.7 | 22.38 | 14.75 | 10.0 | 13.27 | 20.0 | Au1rxx-base64 | 176.126.192.18 |
| 93.18 | shadowsocks | 238.6 | 7.5 | 22.25 | 14.72 | 10.0 | 13.27 | 20.0 | Au1rxx-base64 | 176.126.194.27 |
| 93.17 | shadowsocks | 203.2 | 44.5 | 23.07 | 13.33 | 10.0 | 13.27 | 20.0 | Au1rxx-base64 | 45.86.50.9 |
| 92.83 | vless | 269.2 | 39.9 | 21.55 | 13.5 | 10.0 | 13.04 | 20.0 | Au1rxx-base64 | 176.116.34.7 |
| 92.75 | vless | 355.7 | 16.0 | 19.54 | 14.4 | 10.0 | 13.04 | 20.0 | Au1rxx-base64 | 179.254.94.184 |
| 92.51 | shadowsocks | 197.1 | 65.9 | 23.21 | 12.53 | 10.0 | 13.27 | 20.0 | Au1rxx-base64 | 45.86.50.18 |
| 92.49 | shadowsocks | 229.5 | 17.1 | 22.47 | 14.36 | 10.0 | 13.27 | 20.0 | Au1rxx-base64 | 169.197.142.83 |
| 92.39 | trojan | 266.2 | 18.0 | 21.62 | 14.33 | 10.0 | 12.39 | 20.0 | Au1rxx-base64 | 107.174.218.92 |
| 92.24 | shadowsocks | 266.5 | 17.2 | 21.61 | 14.36 | 10.0 | 13.27 | 20.0 | Au1rxx-base64 | 167.88.61.119 |
| 92.13 | shadowsocks | 280.3 | 6.8 | 21.29 | 14.75 | 10.0 | 13.27 | 20.0 | Au1rxx-base64 | 158.173.4.209 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.963 | 428 | 1956 | prefer |
| Surfboard-tg-mixed | 0.955 | 0.9 | 30 | 8333 | prefer |
| mheidari-all | 0.842 | 0.764 | 288 | 15346 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4675 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3994 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12615 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5152 | observe |
| barry-far-vless | 0.255 | None | 0 | 5307 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4595 | observe |
| Au1rxx-clash | 0.253 | None | 0 | 1956 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| barry-far-Sub2 | 0.195 | None | 0 | 500 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 53 |
| cn-block | TimeoutError | - | 7 |
| 204 | TimeoutError | - | 6 |
| speed | TimeoutError | - | 5 |
| cn-block | ClientOSError | - | 5 |
| 204 | ProxyError | - | 5 |
| 204 | ClientOSError | - | 3 |
| geo | TimeoutError | - | 1 |
| speed | ClientOSError | - | 1 |
| cn-block | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 87 | 70 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
