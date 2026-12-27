# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-27 13:43:31 |
| 运行耗时 | 312.9s |
| 订阅源总数 | 89 |
| 健康订阅源 | 86 |
| 原始节点 | 76557 |
| 去重后节点 | 26661 |
| TCP 可达 | 3000 |
| 真实可用 | 972 |
| Verified 输出 | 2 |
| Global 输出 | 300 |
| All 输出 | 26661 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 4.6 |
| geo | 1.4 |
| tcp | 59.1 |
| probe | 69.3 |
| real_test | 140.7 |
| china_check | 28.3 |
| write_verified | 0.0 |
| generate | 9.5 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42204 |
| vmess | 14997 |
| shadowsocks | 13731 |
| trojan | 3310 |
| hysteria2 | 1196 |
| http | 749 |
| shadowsocksr | 196 |
| socks | 84 |
| anytls | 39 |
| hysteria | 28 |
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
| 101.15 | vless | 252.1 | 0.5 | 21.94 | 14.98 | 10.0 | 14.23 | 20.0 | Au1rxx-base64 | 76.9.109.25 |
| 100.75 | vless | 259.5 | 6.6 | 21.77 | 14.75 | 10.0 | 14.23 | 20.0 | Au1rxx-base64 | 38.114.121.13 |
| 100.72 | vless | 256.3 | 9.5 | 21.85 | 14.64 | 10.0 | 14.23 | 20.0 | Au1rxx-base64 | 173.232.182.52 |
| 100.7 | vless | 254.8 | 1.0 | 21.88 | 14.96 | 10.0 | 14.23 | 20.0 | mheidari-all | 76.9.109.7 |
| 100.51 | vless | 273.7 | 4.2 | 21.44 | 14.84 | 10.0 | 14.23 | 20.0 | Au1rxx-base64 | 173.249.164.7 |
| 100.35 | vless | 277.7 | 3.2 | 21.35 | 14.88 | 10.0 | 14.23 | 20.0 | Au1rxx-base64 | 173.249.164.34 |
| 99.96 | vless | 304.0 | 0.2 | 20.74 | 14.99 | 10.0 | 14.23 | 20.0 | Au1rxx-base64 | 178.93.212.178 |
| 99.51 | vless | 247.6 | 0.4 | 22.05 | 14.99 | 8.24 | 14.23 | 20.0 | Au1rxx-base64 | 173.232.182.97 |
| 99.46 | vless | 269.8 | 0.7 | 21.53 | 14.97 | 10.0 | 14.23 | 20.0 | Au1rxx-base64 | 195.211.98.43 |
| 99.43 | vless | 254.5 | 0.0 | 21.89 | 15.0 | 8.31 | 14.23 | 20.0 | Au1rxx-base64 | 173.232.182.133 |
| 99.18 | vless | 252.0 | 6.1 | 21.95 | 14.77 | 8.23 | 14.23 | 20.0 | Au1rxx-base64 | 173.232.182.79 |
| 99.07 | vless | 263.5 | 3.3 | 21.68 | 14.87 | 8.29 | 14.23 | 20.0 | Au1rxx-base64 | 173.232.182.25 |
| 98.96 | vless | 261.6 | 7.1 | 21.72 | 14.74 | 8.27 | 14.23 | 20.0 | Au1rxx-base64 | 173.232.182.43 |
| 98.94 | vless | 324.6 | 7.5 | 20.26 | 14.72 | 10.0 | 14.23 | 20.0 | mheidari-all | 45.86.51.16 |
| 98.4 | vless | 271.6 | 0.2 | 21.49 | 14.99 | 8.2 | 14.23 | 20.0 | Au1rxx-base64 | 185.215.133.16 |
| 97.98 | vless | 315.7 | 1.9 | 20.47 | 14.93 | 10.0 | 14.23 | 20.0 | Au1rxx-base64 | 178.93.212.142 |
| 97.95 | vless | 256.5 | 1.6 | 21.84 | 14.94 | 8.08 | 14.23 | 20.0 | Au1rxx-base64 | 76.9.109.52 |
| 97.57 | vless | 323.9 | 4.7 | 20.28 | 14.82 | 10.0 | 14.23 | 20.0 | Au1rxx-base64 | 45.86.51.7 |
| 97.35 | vless | 310.9 | 8.0 | 20.58 | 14.7 | 10.0 | 14.23 | 20.0 | Au1rxx-base64 | 178.93.212.115 |
| 97.24 | shadowsocks | 237.5 | 0.5 | 22.28 | 14.98 | 10.0 | 14.48 | 20.0 | mheidari-all | 38.83.113.52 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.557 | 0.477 | 472 | 1996 | observe |
| mheidari-all | 0.525 | 0.444 | 1395 | 17304 | observe |
| Surfboard-tg-mixed | 0.369 | 0.288 | 438 | 7474 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4893 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1996 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3997 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4433 | observe |
| barry-far-vless | 0.255 | None | 0 | 4623 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4288 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| xiaoji235-airport-v2ray-all | 0.207 | 0.0 | 1 | 6732 | observe |
| lorenzazy7kenyon-clash | 0.202 | None | 0 | 665 | observe |
| lorenzazy7kenyon-v2ray-base64 | 0.202 | None | 0 | 665 | observe |
| ermaozi-get_subscribe | 0.196 | None | 0 | 537 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| speed | status | 403 | 1261 |
| test_one_timeout | 15.0s | - | 58 |
| speed | TimeoutError | - | 16 |
| 204 | ProxyError | - | 4 |
| 204 | TimeoutError | - | 3 |
| speed | ClientOSError | - | 1 |
| speed | ClientPayloadError | - | 1 |
| 204 | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 3 | 2 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
