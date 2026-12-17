# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-17 22:20:56 |
| 运行耗时 | 314.2s |
| 订阅源总数 | 87 |
| 健康订阅源 | 85 |
| 原始节点 | 79993 |
| 去重后节点 | 28402 |
| TCP 可达 | 3000 |
| 真实可用 | 878 |
| Verified 输出 | 91 |
| Global 输出 | 300 |
| All 输出 | 28402 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 8.2 |
| geo | 1.6 |
| tcp | 59.9 |
| probe | 105.4 |
| real_test | 98.6 |
| china_check | 25.4 |
| write_verified | 0.1 |
| generate | 15.0 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42310 |
| vmess | 21061 |
| shadowsocks | 10892 |
| trojan | 4026 |
| hysteria2 | 1310 |
| shadowsocksr | 142 |
| http | 127 |
| socks | 45 |
| anytls | 32 |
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
| 100.45 | vless | 212.0 | 4.0 | 22.87 | 14.85 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 176.126.194.7 |
| 100.17 | vless | 218.0 | 7.8 | 22.73 | 14.71 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 176.116.34.7 |
| 100.04 | vless | 232.7 | 2.0 | 22.39 | 14.92 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 38.145.220.193 |
| 98.95 | vless | 280.2 | 1.8 | 21.29 | 14.93 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 173.249.207.201 |
| 98.86 | vless | 272.1 | 9.4 | 21.48 | 14.65 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 38.76.150.25 |
| 98.85 | vless | 271.1 | 10.3 | 21.5 | 14.62 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 50.3.39.43 |
| 98.07 | shadowsocks | 183.5 | 2.0 | 23.53 | 14.92 | 10.0 | 14.12 | 20.0 | Au1rxx-base64 | 169.197.142.83 |
| 97.69 | vless | 335.6 | 1.3 | 20.01 | 14.95 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 23.238.110.6 |
| 97.41 | vless | 212.3 | 4.9 | 22.86 | 14.82 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 185.204.92.16 |
| 97.38 | vless | 265.8 | 52.5 | 21.62 | 13.03 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 45.43.206.160 |
| 97.35 | vless | 213.8 | 5.7 | 22.83 | 14.79 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 45.43.192.16 |
| 97.22 | shadowsocks | 216.1 | 4.9 | 22.78 | 14.82 | 10.0 | 14.12 | 20.0 | Au1rxx-base64 | 31.59.70.18 |
| 97.19 | vless | 227.1 | 1.6 | 22.52 | 14.94 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 176.126.194.16 |
| 97.11 | shadowsocks | 227.8 | 0.3 | 22.5 | 14.99 | 10.0 | 14.12 | 20.0 | Au1rxx-base64 | 176.116.34.9 |
| 97.07 | shadowsocks | 226.5 | 2.0 | 22.53 | 14.92 | 10.0 | 14.12 | 20.0 | Au1rxx-base64 | 158.173.4.209 |
| 96.98 | vless | 220.9 | 11.1 | 22.66 | 14.59 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 176.126.194.34 |
| 96.79 | shadowsocks | 240.8 | 0.9 | 22.2 | 14.97 | 10.0 | 14.12 | 20.0 | Au1rxx-base64 | 67.220.70.102 |
| 96.7 | shadowsocks | 187.4 | 10.2 | 23.44 | 14.62 | 10.0 | 14.12 | 20.0 | Au1rxx-base64 | 176.116.34.18 |
| 96.09 | shadowsocks | 251.9 | 12.9 | 21.95 | 14.52 | 10.0 | 14.12 | 20.0 | Au1rxx-base64 | 45.86.50.18 |
| 95.98 | vless | 236.6 | 4.1 | 22.3 | 14.85 | 10.0 | 12.73 | 20.0 | Au1rxx-base64 | 176.126.194.25 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.958 | 432 | 1950 | prefer |
| mheidari-all | 0.956 | 0.879 | 248 | 15346 | prefer |
| Surfboard-tg-mixed | 0.939 | 0.862 | 282 | 8208 | prefer |
| xiaoji235-airport-v2ray-all | 0.391 | 1.0 | 2 | 6732 | observe |
| tg-LonUp_M | 0.26 | 1.0 | 1 | 132 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4675 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3994 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12826 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5081 | observe |
| barry-far-vless | 0.255 | None | 0 | 5287 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4595 | observe |
| Au1rxx-clash | 0.253 | None | 0 | 1950 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 59 |
| cn-block | TimeoutError | - | 7 |
| speed | TimeoutError | - | 7 |
| 204 | ProxyError | - | 4 |
| 204 | TimeoutError | - | 3 |
| 204 | ClientOSError | - | 3 |
| cn-block | ClientOSError | - | 2 |
| speed | ClientOSError | - | 1 |
| cn-block | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 77 | 91 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
