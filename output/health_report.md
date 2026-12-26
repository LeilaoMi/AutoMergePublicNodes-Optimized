# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-26 06:18:50 |
| 运行耗时 | 324.3s |
| 订阅源总数 | 89 |
| 健康订阅源 | 85 |
| 原始节点 | 83248 |
| 去重后节点 | 30074 |
| TCP 可达 | 3000 |
| 真实可用 | 2194 |
| Verified 输出 | 4 |
| Global 输出 | 300 |
| All 输出 | 30074 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 4.6 |
| geo | 1.4 |
| tcp | 55.2 |
| probe | 69.7 |
| real_test | 158.2 |
| china_check | 25.4 |
| generate | 9.8 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 41883 |
| vmess | 22138 |
| shadowsocks | 13043 |
| trojan | 3859 |
| hysteria2 | 1250 |
| http | 736 |
| shadowsocksr | 163 |
| socks | 91 |
| anytls | 39 |
| hysteria | 23 |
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
| 100.7 | vless | 250.3 | 5.4 | 21.98 | 14.8 | 10.0 | 13.92 | 20.0 | mheidari-all | 67.220.95.152 |
| 100.62 | vless | 254.3 | 5.1 | 21.89 | 14.81 | 10.0 | 13.92 | 20.0 | mheidari-all | 67.220.95.197 |
| 100.58 | vless | 257.4 | 0.6 | 21.82 | 14.98 | 10.0 | 13.92 | 20.0 | Au1rxx-base64 | 40.27.216.43 |
| 100.56 | vless | 254.9 | 6.3 | 21.88 | 14.76 | 10.0 | 13.92 | 20.0 | mheidari-all | 67.220.95.205 |
| 100.45 | vless | 261.3 | 5.3 | 21.73 | 14.8 | 10.0 | 13.92 | 20.0 | Au1rxx-base64 | 45.86.51.7 |
| 100.41 | vless | 264.0 | 4.9 | 21.67 | 14.82 | 10.0 | 13.92 | 20.0 | mheidari-all | 67.220.95.227 |
| 100.38 | vless | 264.3 | 5.4 | 21.66 | 14.8 | 10.0 | 13.92 | 20.0 | mheidari-all | 38.86.135.127 |
| 100.34 | vless | 266.5 | 4.9 | 21.61 | 14.81 | 10.0 | 13.92 | 20.0 | mheidari-all | 45.86.51.16 |
| 100.33 | vless | 271.9 | 2.0 | 21.48 | 14.93 | 10.0 | 13.92 | 20.0 | mheidari-all | 38.114.121.13 |
| 100.29 | vless | 271.0 | 0.1 | 21.5 | 15.0 | 10.0 | 13.92 | 20.0 | Au1rxx-base64 | 40.27.216.52 |
| 100.25 | vless | 267.8 | 0.4 | 21.58 | 14.99 | 10.0 | 13.92 | 20.0 | Au1rxx-base64 | 40.27.216.34 |
| 100.24 | vless | 262.9 | 1.3 | 21.69 | 14.95 | 10.0 | 13.92 | 20.0 | Au1rxx-base64 | 40.27.216.16 |
| 100.19 | vless | 275.8 | 3.1 | 21.39 | 14.88 | 10.0 | 13.92 | 20.0 | Au1rxx-base64 | 40.27.216.7 |
| 100.11 | vless | 275.7 | 0.3 | 21.4 | 14.99 | 10.0 | 13.92 | 20.0 | Au1rxx-base64 | 40.27.216.70 |
| 99.97 | vless | 239.1 | 0.1 | 22.24 | 14.99 | 8.82 | 13.92 | 20.0 | Au1rxx-base64 | 5.161.29.23 |
| 99.85 | vless | 295.5 | 0.2 | 20.94 | 14.99 | 10.0 | 13.92 | 20.0 | Au1rxx-base64 | 178.93.212.7 |
| 99.84 | shadowsocks | 51.8 | 2.9 | 25.0 | 14.89 | 10.0 | 14.45 | 20.0 | mheidari-all | 79.127.248.74 |
| 99.84 | vless | 295.5 | 0.6 | 20.94 | 14.98 | 10.0 | 13.92 | 20.0 | Au1rxx-base64 | 178.93.212.205 |
| 99.83 | shadowsocks | 55.6 | 3.1 | 25.0 | 14.88 | 10.0 | 14.45 | 20.0 | mheidari-all | 216.152.155.89 |
| 99.81 | vless | 269.4 | 0.7 | 21.54 | 14.97 | 10.0 | 13.92 | 20.0 | Au1rxx-base64 | 40.27.216.79 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.966 | 504 | 1991 | prefer |
| Surfboard-tg-mixed | 1.0 | 0.938 | 437 | 7557 | prefer |
| mheidari-all | 1.0 | 0.965 | 1340 | 18844 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| ermaozi | 0.334 | 1.0 | 2 | 575 | observe |
| ninja-vless | 0.325 | 1.0 | 1 | 1757 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4898 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1991 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 13605 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4471 | observe |
| barry-far-vless | 0.255 | None | 0 | 4611 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4787 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| lorenzazy7kenyon-clash | 0.199 | None | 0 | 608 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 60 |
| speed | TimeoutError | - | 11 |
| 204 | ProxyError | - | 6 |
| 204 | TimeoutError | - | 4 |
| geo | TimeoutError | - | 3 |
| 204 | ClientOSError | - | 3 |
| geo | ProxyError | - | 2 |
| latency-too-low | 20.2ms | - | 1 |
| latency-too-low | 24.0ms | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | True | 4 | 1 | 0.5 |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
