# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-07 08:39:42 |
| 运行耗时 | 305.5s |
| 订阅源总数 | 107 |
| 健康订阅源 | 85 |
| 原始节点 | 79606 |
| 去重后节点 | 28454 |
| TCP 可达 | 3000 |
| 真实可用 | 336 |
| Verified 输出 | 86 |
| Global 输出 | 300 |
| All 输出 | 28454 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.6 |
| geo | 1.5 |
| tcp | 81.3 |
| probe | 96.7 |
| real_test | 78.5 |
| china_check | 25.5 |
| write_verified | 0.1 |
| generate | 15.5 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45743 |
| vmess | 17234 |
| shadowsocks | 9742 |
| trojan | 4423 |
| hysteria2 | 1942 |
| http | 177 |
| shadowsocksr | 146 |
| socks | 84 |
| anytls | 60 |
| hysteria | 33 |
| tuic | 22 |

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
| 90.72 | vless | 323.2 | 0.5 | 20.3 | 14.98 | 10.0 | 9.32 | 16.12 | Au1rxx-base64 | 38.91.101.196 |
| 90.69 | vless | 324.4 | 0.6 | 20.27 | 14.98 | 10.0 | 9.32 | 16.12 | Au1rxx-base64 | 149.40.57.135 |
| 90.68 | hysteria2 | 239.8 | 9.9 | 22.23 | 14.63 | 10.0 | 13.7 | 16.12 | Au1rxx-base64 | 84.32.54.215 |
| 90.67 | vless | 326.0 | 0.1 | 20.23 | 15.0 | 10.0 | 9.32 | 16.12 | Au1rxx-base64 | 185.95.231.156 |
| 90.54 | vless | 314.3 | 1.0 | 20.5 | 14.96 | 9.64 | 9.32 | 16.12 | Au1rxx-base64 | 38.91.101.135 |
| 90.48 | vless | 333.6 | 0.5 | 20.06 | 14.98 | 10.0 | 9.32 | 16.12 | Au1rxx-base64 | 169.40.42.89 |
| 89.8 | vless | 362.2 | 0.7 | 19.39 | 14.97 | 10.0 | 9.32 | 16.12 | Au1rxx-base64 | 169.40.42.229 |
| 89.68 | shadowsocks | 242.0 | 4.4 | 22.18 | 14.84 | 10.0 | 11.04 | 16.12 | Au1rxx-base64 | 185.230.230.18 |
| 89.66 | shadowsocks | 259.1 | 7.6 | 21.78 | 14.72 | 10.0 | 11.04 | 16.12 | Au1rxx-base64 | 108.181.133.138 |
| 89.65 | vless | 370.1 | 0.1 | 19.21 | 15.0 | 10.0 | 9.32 | 16.12 | Au1rxx-base64 | 169.40.42.202 |
| 89.51 | shadowsocks | 242.0 | 4.7 | 22.18 | 14.82 | 9.85 | 11.04 | 16.12 | Au1rxx-base64 | 45.86.51.18 |
| 88.82 | shadowsocks | 291.6 | 9.7 | 21.03 | 14.63 | 10.0 | 11.04 | 16.12 | Au1rxx-base64 | 67.220.73.247 |
| 88.79 | shadowsocks | 287.0 | 0.3 | 21.14 | 14.99 | 10.0 | 11.04 | 16.12 | Au1rxx-base64 | 193.151.160.9 |
| 88.3 | shadowsocks | 301.2 | 4.2 | 20.8 | 14.84 | 10.0 | 11.04 | 16.12 | Au1rxx-base64 | 38.107.226.140 |
| 88.18 | shadowsocks | 331.9 | 1.9 | 20.09 | 14.93 | 10.0 | 11.04 | 16.12 | Au1rxx-base64 | 15.204.247.244 |
| 87.92 | vless | 369.6 | 1.9 | 19.22 | 14.93 | 10.0 | 9.32 | 16.12 | Au1rxx-base64 | 38.91.106.247 |
| 87.76 | shadowsocks | 321.0 | 6.7 | 20.35 | 14.75 | 10.0 | 11.04 | 16.12 | Au1rxx-base64 | 216.106.178.169 |
| 87.59 | shadowsocks | 300.6 | 12.4 | 20.82 | 14.54 | 9.57 | 11.04 | 16.12 | Au1rxx-base64 | 169.197.140.247 |
| 87.41 | vless | 335.4 | 1.1 | 20.01 | 14.96 | 10.0 | 9.32 | 16.12 | Au1rxx-base64 | 169.40.42.231 |
| 87.41 | shadowsocks | 351.2 | 1.5 | 19.65 | 14.94 | 9.66 | 11.04 | 16.12 | Au1rxx-base64 | 134.195.198.163 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.993 | 1.0 | 36 | 475 | prefer |
| Au1rxx-base64 | 0.881 | 0.813 | 241 | 1747 | prefer |
| mheidari-all | 0.573 | 0.493 | 205 | 15217 | observe |
| ripaojiedian-freenode | 0.44 | 1.0 | 5 | 16 | observe |
| Surfboard-tg-mixed | 0.391 | 1.0 | 2 | 8516 | observe |
| tg-oneclickvpnkeys | 0.315 | 1.0 | 2 | 103 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4731 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3997 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12176 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5418 | observe |
| barry-far-vless | 0.255 | None | 0 | 5629 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4473 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.245 | None | 0 | 1747 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 104 |
| 204 | TimeoutError | - | 11 |
| speed | ClientOSError | - | 10 |
| 204 | ClientOSError | - | 5 |
| geo | ClientOSError | - | 5 |
| speed | TimeoutError | - | 4 |
| 204 | ProxyError | - | 3 |
| cn-block | TimeoutError | - | 2 |
| cn-block | ClientOSError | - | 2 |
| geo | ProxyError | - | 2 |
| speed | ClientPayloadError | - | 1 |
| cn-block | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 68 | 86 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
