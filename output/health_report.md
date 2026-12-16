# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-16 08:47:16 |
| 运行耗时 | 297.4s |
| 订阅源总数 | 107 |
| 健康订阅源 | 86 |
| 原始节点 | 79822 |
| 去重后节点 | 28424 |
| TCP 可达 | 3000 |
| 真实可用 | 387 |
| Verified 输出 | 37 |
| Global 输出 | 300 |
| All 输出 | 28424 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.9 |
| geo | 1.4 |
| tcp | 84.9 |
| probe | 79.1 |
| real_test | 80.7 |
| china_check | 33.5 |
| write_verified | 0.0 |
| generate | 11.9 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 44687 |
| vmess | 19133 |
| shadowsocks | 9862 |
| trojan | 4247 |
| hysteria2 | 1484 |
| shadowsocksr | 146 |
| http | 115 |
| socks | 53 |
| anytls | 41 |
| tuic | 30 |
| hysteria | 24 |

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
| 94.58 | vless | 292.7 | 2.7 | 21.0 | 14.9 | 10.0 | 11.76 | 19.28 | Au1rxx-base64 | 38.145.220.193 |
| 93.56 | shadowsocks | 255.2 | 1.2 | 21.87 | 14.95 | 10.0 | 11.96 | 19.28 | Au1rxx-base64 | 137.184.89.151 |
| 93.14 | shadowsocks | 256.0 | 0.4 | 21.85 | 14.99 | 10.0 | 11.96 | 19.28 | Au1rxx-base64 | 169.197.142.68 |
| 91.53 | vless | 269.1 | 1.6 | 21.55 | 14.94 | 10.0 | 11.76 | 19.28 | Au1rxx-base64 | 173.249.207.201 |
| 91.42 | vless | 287.5 | 0.1 | 21.12 | 15.0 | 6.58 | 11.76 | 19.28 | Au1rxx-base64 | 172.235.50.209 |
| 90.75 | vless | 290.6 | 1.7 | 21.05 | 14.94 | 6.57 | 11.76 | 19.28 | Au1rxx-base64 | 172.235.51.71 |
| 89.85 | vless | 271.6 | 5.0 | 21.49 | 14.81 | 10.0 | 11.76 | 19.28 | Au1rxx-base64 | 38.80.191.149 |
| 89.4 | vless | 258.8 | 0.4 | 21.79 | 14.99 | 10.0 | 11.76 | 19.28 | Au1rxx-base64 | 45.43.206.160 |
| 89.39 | vless | 286.3 | 10.2 | 21.15 | 14.62 | 4.76 | 11.76 | 19.28 | Au1rxx-base64 | 172.235.32.253 |
| 88.12 | http | 221.9 | 0.8 | 22.64 | 14.97 | 0.0 | 14.29 | 18.72 | ermaozi | 172.64.69.89 |
| 88.08 | trojan | 269.6 | 1.2 | 21.54 | 14.95 | 10.0 | 12.86 | 19.28 | Au1rxx-base64 | 107.174.218.92 |
| 87.95 | http | 229.6 | 0.4 | 22.46 | 14.98 | 0.0 | 14.29 | 18.72 | ermaozi | 172.64.68.89 |
| 87.94 | vless | 314.0 | 0.3 | 20.51 | 14.99 | 10.0 | 11.76 | 19.28 | Au1rxx-base64 | 23.238.110.6 |
| 87.67 | vless | 335.3 | 0.7 | 20.02 | 14.97 | 3.86 | 11.76 | 19.28 | Au1rxx-base64 | 38.76.150.25 |
| 87.52 | vless | 368.3 | 3.9 | 19.25 | 14.85 | 9.8 | 11.76 | 19.28 | Au1rxx-base64 | 172.105.197.24 |
| 87.49 | vless | 366.2 | 0.7 | 19.3 | 14.97 | 9.79 | 11.76 | 19.28 | Au1rxx-base64 | 45.76.100.165 |
| 87.44 | vless | 388.2 | 1.4 | 18.79 | 14.95 | 9.8 | 11.76 | 19.28 | Au1rxx-base64 | 158.101.151.157 |
| 87.32 | vless | 422.5 | 0.5 | 18.0 | 14.98 | 8.1 | 11.76 | 19.28 | Au1rxx-base64 | 38.128.66.32 |
| 87.22 | trojan | 287.4 | 14.0 | 21.13 | 14.47 | 10.0 | 12.86 | 19.28 | Au1rxx-base64 | 38.80.191.149 |
| 87.19 | vless | 364.7 | 0.5 | 19.34 | 14.98 | 9.26 | 11.76 | 19.28 | Au1rxx-base64 | 139.162.91.137 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.987 | 0.917 | 288 | 1826 | prefer |
| ermaozi | 0.94 | 1.0 | 19 | 452 | prefer |
| Surfboard-tg-mixed | 0.906 | 0.857 | 21 | 8141 | prefer |
| mheidari-all | 0.701 | 0.623 | 138 | 15407 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6752 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4899 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12403 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5153 | observe |
| barry-far-vless | 0.255 | None | 0 | 5361 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4500 | observe |
| Au1rxx-clash | 0.248 | None | 0 | 1826 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 49 |
| 204 | TimeoutError | - | 7 |
| geo | ClientOSError | - | 7 |
| cn-block | ClientOSError | - | 4 |
| 204 | ProxyError | - | 4 |
| speed | TimeoutError | - | 3 |
| cn-block | TimeoutError | - | 2 |
| speed | ClientOSError | - | 1 |
| 204 | ClientOSError | - | 1 |
| geo | TimeoutError | - | 1 |
| cn-block | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 39 | 37 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
