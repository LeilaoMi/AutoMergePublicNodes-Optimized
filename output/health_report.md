# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-11-30 08:47:24 |
| 运行耗时 | 301.0s |
| 订阅源总数 | 107 |
| 健康订阅源 | 86 |
| 原始节点 | 77932 |
| 去重后节点 | 27002 |
| TCP 可达 | 3000 |
| 真实可用 | 408 |
| Verified 输出 | 78 |
| Global 输出 | 300 |
| All 输出 | 27002 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 4.9 |
| geo | 1.4 |
| tcp | 81.8 |
| probe | 90.1 |
| real_test | 82.3 |
| china_check | 29.9 |
| write_verified | 0.0 |
| generate | 10.7 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45927 |
| vmess | 15322 |
| shadowsocks | 9588 |
| trojan | 5002 |
| hysteria2 | 1641 |
| shadowsocksr | 151 |
| http | 133 |
| socks | 81 |
| anytls | 42 |
| hysteria | 33 |
| tuic | 12 |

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
| 87.73 | http | 289.0 | 1.5 | 21.09 | 14.94 | 0.0 | 14.48 | 19.72 | ermaozi | 172.64.69.89 |
| 86.9 | shadowsocks | 204.5 | 1.5 | 23.05 | 14.94 | 10.0 | 10.95 | 16.96 | Au1rxx-base64 | 149.22.95.183 |
| 86.79 | hysteria2 | 212.7 | 59.9 | 22.85 | 12.75 | 3.5 | 12.0 | 16.96 | Au1rxx-base64 | 66.94.121.46 |
| 86.74 | shadowsocks | 277.4 | 0.2 | 21.36 | 14.99 | 10.0 | 10.95 | 16.96 | Au1rxx-base64 | 173.244.56.9 |
| 84.87 | http | 266.2 | 2.2 | 21.62 | 14.92 | 0.0 | 14.48 | 19.72 | ermaozi | 38.95.111.226 |
| 84.24 | shadowsocks | 275.0 | 2.3 | 21.41 | 14.92 | 10.0 | 10.95 | 16.96 | Au1rxx-base64 | 95.215.201.18 |
| 84.04 | http | 296.2 | 0.8 | 20.92 | 14.97 | 0.0 | 14.48 | 19.72 | ermaozi | 138.199.35.200 |
| 83.94 | shadowsocks | 332.4 | 0.1 | 20.08 | 15.0 | 10.0 | 10.95 | 16.96 | Au1rxx-base64 | 156.146.38.170 |
| 83.6 | shadowsocks | 325.3 | 4.4 | 20.25 | 14.83 | 10.0 | 10.95 | 16.96 | Au1rxx-base64 | 156.146.38.168 |
| 83.03 | shadowsocks | 283.5 | 0.4 | 21.22 | 14.99 | 9.85 | 10.95 | 16.96 | Au1rxx-base64 | 149.22.87.240 |
| 82.98 | shadowsocks | 362.9 | 0.3 | 19.38 | 14.99 | 10.0 | 10.95 | 16.96 | Au1rxx-base64 | 37.19.198.244 |
| 82.96 | shadowsocks | 363.0 | 0.5 | 19.38 | 14.98 | 10.0 | 10.95 | 16.96 | Au1rxx-base64 | 37.19.198.236 |
| 82.95 | shadowsocks | 283.4 | 0.5 | 21.22 | 14.98 | 9.9 | 10.95 | 16.96 | Au1rxx-base64 | 149.22.87.204 |
| 82.68 | shadowsocks | 377.4 | 1.2 | 19.04 | 14.96 | 9.99 | 10.95 | 16.96 | Au1rxx-base64 | 37.19.198.243 |
| 82.59 | shadowsocks | 357.3 | 1.2 | 19.51 | 14.95 | 9.86 | 10.95 | 16.96 | Au1rxx-base64 | 45.86.51.18 |
| 82.5 | shadowsocks | 371.1 | 4.1 | 19.19 | 14.85 | 10.0 | 10.95 | 16.96 | Au1rxx-base64 | 185.230.230.18 |
| 81.89 | shadowsocks | 282.9 | 1.4 | 21.23 | 14.95 | 9.85 | 10.95 | 16.96 | Au1rxx-base64 | 149.22.87.241 |
| 81.85 | shadowsocks | 365.7 | 1.0 | 19.31 | 14.96 | 9.86 | 10.95 | 16.96 | Au1rxx-base64 | 193.151.163.18 |
| 81.53 | shadowsocks | 278.7 | 1.1 | 21.33 | 14.96 | 10.0 | 10.95 | 16.96 | Au1rxx-base64 | 173.244.56.6 |
| 80.91 | hysteria2 | 305.5 | 14.0 | 20.71 | 14.48 | 0.0 | 12.0 | 14.82 | mheidari-all | 172.87.24.53 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.985 | 1.0 | 29 | 427 | prefer |
| Surfboard-tg-mixed | 0.863 | 0.787 | 141 | 8271 | prefer |
| Au1rxx-base64 | 0.771 | 0.703 | 145 | 1751 | prefer |
| mheidari-all | 0.733 | 0.654 | 257 | 14114 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6752 | observe |
| ermaozi-get_subscribe | 0.27 | 1.0 | 1 | 372 | observe |
| tg-LonUp_M | 0.262 | 1.0 | 1 | 169 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4864 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3997 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 11872 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5416 | observe |
| barry-far-vless | 0.255 | None | 0 | 5597 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4457 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.245 | None | 0 | 1751 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 115 |
| 204 | ProxyError | - | 9 |
| 204 | TimeoutError | - | 9 |
| speed | ClientOSError | - | 9 |
| 204 | ClientOSError | - | 6 |
| cn-block | TimeoutError | - | 4 |
| speed | TimeoutError | - | 4 |
| geo | ClientOSError | - | 3 |
| geo | ProxyError | - | 2 |
| speed | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 35 | 78 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
