# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-20 12:42:35 |
| 运行耗时 | 285.3s |
| 订阅源总数 | 87 |
| 健康订阅源 | 86 |
| 原始节点 | 83237 |
| 去重后节点 | 29931 |
| TCP 可达 | 3000 |
| 真实可用 | 736 |
| Verified 输出 | 60 |
| Global 输出 | 300 |
| All 输出 | 29931 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 8.8 |
| geo | 1.4 |
| tcp | 60.9 |
| probe | 83.8 |
| real_test | 84.1 |
| china_check | 34.6 |
| write_verified | 0.0 |
| generate | 11.6 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 43506 |
| vmess | 22470 |
| shadowsocks | 11425 |
| trojan | 4021 |
| hysteria2 | 1308 |
| http | 210 |
| shadowsocksr | 173 |
| socks | 40 |
| anytls | 33 |
| hysteria | 26 |
| tuic | 25 |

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
| 102.25 | vless | 207.0 | 2.5 | 22.99 | 14.91 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 173.232.201.52 |
| 102.18 | vless | 208.0 | 3.6 | 22.96 | 14.87 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 173.232.201.25 |
| 101.36 | vless | 204.0 | 1.3 | 23.06 | 14.95 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 173.232.201.7 |
| 100.47 | vless | 242.0 | 1.0 | 22.18 | 14.96 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.192.16 |
| 100.25 | vless | 244.6 | 0.9 | 22.11 | 14.97 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 79.110.53.18 |
| 100.15 | vless | 254.4 | 1.0 | 21.89 | 14.96 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.192.34 |
| 100.03 | vless | 246.9 | 4.2 | 22.06 | 14.84 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 172.252.128.7 |
| 99.94 | vless | 243.1 | 2.0 | 22.15 | 14.93 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 176.126.194.7 |
| 99.84 | vless | 245.4 | 1.4 | 22.1 | 14.95 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 169.197.142.126 |
| 99.81 | vless | 242.0 | 2.1 | 22.18 | 14.92 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 176.126.194.16 |
| 99.8 | vless | 242.6 | 1.6 | 22.16 | 14.94 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 45.86.49.7 |
| 99.7 | vless | 248.3 | 0.5 | 22.03 | 14.98 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 176.126.194.25 |
| 99.69 | vless | 248.4 | 0.7 | 22.03 | 14.97 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 167.88.61.61 |
| 99.58 | vless | 252.4 | 4.2 | 21.93 | 14.84 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 188.208.51.16 |
| 99.5 | vless | 257.0 | 0.8 | 21.83 | 14.97 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.7 |
| 99.49 | vless | 262.0 | 2.0 | 21.71 | 14.92 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.151 |
| 99.44 | vless | 245.5 | 2.2 | 22.09 | 14.92 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 172.252.128.43 |
| 99.42 | vless | 260.0 | 0.4 | 21.76 | 14.98 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.61 |
| 99.37 | vless | 264.1 | 0.7 | 21.66 | 14.97 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.34 |
| 99.29 | vless | 258.4 | 1.7 | 21.8 | 14.94 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.160 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.972 | 283 | 1995 | prefer |
| Surfboard-tg-mixed | 1.0 | 0.969 | 162 | 8465 | prefer |
| mheidari-all | 0.999 | 0.922 | 319 | 17146 | prefer |
| ermaozi | 0.496 | 1.0 | 6 | 478 | observe |
| SoliSpirit-all | 0.349 | 0.667 | 3 | 13745 | observe |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| ermaozi-get_subscribe | 0.27 | 1.0 | 1 | 379 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4849 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1995 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3992 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5023 | observe |
| barry-far-vless | 0.255 | None | 0 | 5228 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4562 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 28 |
| 204 | ProxyError | - | 2 |
| geo | ProxyError | - | 2 |
| 204 | TimeoutError | - | 2 |
| 204 | ClientOSError | - | 2 |
| speed | ProxyError | - | 1 |
| speed | TimeoutError | - | 1 |
| speed | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 80 | 60 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
