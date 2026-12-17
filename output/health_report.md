# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-17 21:59:47 |
| 运行耗时 | 251.8s |
| 订阅源总数 | 87 |
| 健康订阅源 | 85 |
| 原始节点 | 79983 |
| 去重后节点 | 28402 |
| TCP 可达 | 3000 |
| 真实可用 | 699 |
| Verified 输出 | 77 |
| Global 输出 | 300 |
| All 输出 | 28402 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.1 |
| geo | 1.4 |
| tcp | 55.9 |
| probe | 72.1 |
| real_test | 82.5 |
| china_check | 25.4 |
| write_verified | 0.0 |
| generate | 9.3 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42308 |
| vmess | 21071 |
| shadowsocks | 10876 |
| trojan | 4024 |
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
| 98.19 | vless | 220.4 | 7.5 | 22.68 | 14.72 | 10.0 | 11.79 | 20.0 | Au1rxx-base64 | 176.116.34.7 |
| 98.19 | vless | 269.0 | 2.8 | 21.55 | 14.89 | 10.0 | 11.79 | 20.0 | Au1rxx-base64 | 185.215.133.16 |
| 97.85 | vless | 246.6 | 1.2 | 22.07 | 14.96 | 10.0 | 11.79 | 20.0 | Au1rxx-base64 | 45.43.206.160 |
| 97.77 | vless | 283.7 | 6.2 | 21.21 | 14.77 | 10.0 | 11.79 | 20.0 | Au1rxx-base64 | 173.249.207.201 |
| 97.17 | shadowsocks | 184.4 | 0.9 | 23.51 | 14.97 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 45.86.50.18 |
| 97.13 | shadowsocks | 181.8 | 3.3 | 23.57 | 14.87 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 45.86.50.9 |
| 97.03 | vless | 293.9 | 7.2 | 20.98 | 14.73 | 10.0 | 11.79 | 20.0 | Au1rxx-base64 | 23.238.110.6 |
| 97.0 | shadowsocks | 187.5 | 3.4 | 23.44 | 14.87 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 188.208.51.18 |
| 96.65 | shadowsocks | 206.2 | 1.0 | 23.0 | 14.96 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 176.116.34.9 |
| 95.92 | shadowsocks | 233.8 | 3.7 | 22.37 | 14.86 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 66.163.114.236 |
| 95.81 | vless | 268.3 | 0.7 | 21.57 | 14.97 | 10.0 | 11.79 | 20.0 | Au1rxx-base64 | 38.145.220.193 |
| 95.66 | shadowsocks | 225.4 | 1.6 | 22.56 | 14.94 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 176.126.192.18 |
| 95.63 | shadowsocks | 210.6 | 25.5 | 22.9 | 14.04 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 31.59.70.18 |
| 95.63 | shadowsocks | 239.4 | 7.9 | 22.24 | 14.7 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 76.9.109.9 |
| 95.41 | shadowsocks | 227.7 | 1.8 | 22.51 | 14.93 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 176.126.194.27 |
| 95.39 | vless | 178.6 | 1.0 | 23.64 | 14.96 | 10.0 | 11.79 | 20.0 | Au1rxx-base64 | 188.208.51.16 |
| 94.83 | shadowsocks | 233.7 | 5.7 | 22.37 | 14.79 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 158.173.4.209 |
| 94.77 | vless | 361.0 | 0.7 | 19.42 | 14.97 | 10.0 | 11.79 | 20.0 | Au1rxx-base64 | 38.76.150.25 |
| 94.76 | shadowsocks | 282.2 | 4.7 | 21.25 | 14.82 | 10.0 | 13.19 | 20.0 | Au1rxx-base64 | 169.150.221.193 |
| 94.68 | vless | 296.8 | 0.5 | 20.91 | 14.98 | 10.0 | 11.79 | 20.0 | Au1rxx-base64 | 50.3.39.43 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.956 | 429 | 1950 | prefer |
| mheidari-all | 0.947 | 0.87 | 299 | 15346 | prefer |
| Surfboard-tg-mixed | 0.924 | 0.867 | 30 | 8208 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| tg-LonUp_M | 0.317 | 1.0 | 2 | 132 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4675 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3994 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12815 | observe |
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
| test_one_timeout | 15.0s | - | 43 |
| 204 | ClientOSError | - | 5 |
| cn-block | TimeoutError | - | 4 |
| speed | TimeoutError | - | 4 |
| 204 | TimeoutError | - | 3 |
| cn-block | ProxyError | - | 1 |
| geo | TimeoutError | - | 1 |
| cn-block | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 77 | 77 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
