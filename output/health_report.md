# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-28 22:49:14 |
| 运行耗时 | 344.8s |
| 订阅源总数 | 89 |
| 健康订阅源 | 85 |
| 原始节点 | 73435 |
| 去重后节点 | 24821 |
| TCP 可达 | 3000 |
| 真实可用 | 875 |
| Verified 输出 | 3 |
| Global 输出 | 300 |
| All 输出 | 24821 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.4 |
| geo | 25.4 |
| tcp | 55.4 |
| probe | 71.0 |
| real_test | 149.1 |
| china_check | 30.5 |
| write_verified | 0.0 |
| generate | 8.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42504 |
| vmess | 14437 |
| shadowsocks | 11191 |
| trojan | 3012 |
| hysteria2 | 1304 |
| http | 659 |
| shadowsocksr | 164 |
| socks | 78 |
| hysteria | 34 |
| anytls | 31 |
| tuic | 21 |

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
| 86.32 | vless | 186.7 | 1.2 | 23.46 | 14.95 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 188.208.51.16 |
| 85.72 | vless | 210.8 | 2.5 | 22.9 | 14.91 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 45.86.50.7 |
| 85.44 | vless | 216.8 | 6.2 | 22.76 | 14.77 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 173.232.201.61 |
| 85.29 | vless | 188.3 | 1.2 | 23.42 | 14.96 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 44.227.253.200 |
| 84.98 | vless | 232.0 | 4.5 | 22.41 | 14.83 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 185.204.92.7 |
| 84.72 | vless | 257.6 | 0.4 | 21.82 | 14.99 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 185.215.133.7 |
| 84.55 | vless | 242.9 | 1.1 | 22.16 | 14.96 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 45.43.206.7 |
| 84.53 | vless | 264.2 | 1.1 | 21.66 | 14.96 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 185.215.133.16 |
| 84.51 | vless | 258.6 | 0.8 | 21.79 | 14.97 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 185.204.92.16 |
| 84.41 | vless | 210.1 | 6.6 | 22.91 | 14.75 | 10.0 | 6.73 | 10.02 | mheidari-all | 45.86.50.16 |
| 83.26 | vless | 240.5 | 9.9 | 22.21 | 14.63 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 185.116.173.16 |
| 82.38 | vless | 249.3 | 7.4 | 22.01 | 14.72 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 176.126.192.16 |
| 82.24 | vless | 249.8 | 3.0 | 22.0 | 14.89 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 176.126.192.7 |
| 81.62 | vless | 268.4 | 1.5 | 21.56 | 14.94 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 45.86.49.16 |
| 81.51 | shadowsocks | 179.3 | 2.6 | 23.63 | 14.9 | 10.0 | 6.3 | 11.18 | Au1rxx-base64 | 188.208.51.18 |
| 81.44 | vless | 259.4 | 3.3 | 21.77 | 14.88 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 45.86.49.7 |
| 81.31 | vless | 187.4 | 1.1 | 23.44 | 14.96 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 173.232.201.34 |
| 81.06 | vless | 271.2 | 2.3 | 21.5 | 14.91 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 172.252.128.7 |
| 80.97 | vless | 228.6 | 0.2 | 22.49 | 14.99 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 176.116.34.7 |
| 80.94 | vless | 286.0 | 0.2 | 21.16 | 14.99 | 10.0 | 6.73 | 11.18 | Au1rxx-base64 | 45.86.48.16 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.643 | 0.563 | 648 | 1995 | observe |
| mheidari-all | 0.575 | 0.495 | 984 | 16877 | observe |
| Surfboard-tg-mixed | 0.424 | 0.339 | 62 | 7430 | observe |
| SoliSpirit-all | 0.287 | 0.5 | 2 | 9032 | observe |
| tg-OutlineReleasedKey | 0.257 | 1.0 | 1 | 49 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4633 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1995 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3997 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4457 | observe |
| barry-far-vless | 0.255 | None | 0 | 4642 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6732 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| mahdibland-V2RayAggregator | 0.243 | None | 0 | 1702 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| lorenzazy7kenyon-v2ray-base64 | 0.203 | None | 0 | 688 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| speed | status | 403 | 750 |
| test_one_timeout | 15.0s | - | 67 |
| 204 | ProxyError | - | 4 |
| geo | ProxyError | - | 2 |
| speed | ClientOSError | - | 2 |
| latency-too-low | 25.4ms | - | 1 |
| speed | TimeoutError | - | 1 |
| 204 | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 2 | 3 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
