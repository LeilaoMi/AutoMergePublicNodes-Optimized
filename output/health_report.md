# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-13 22:01:40 |
| 运行耗时 | 322.4s |
| 订阅源总数 | 107 |
| 健康订阅源 | 87 |
| 原始节点 | 80701 |
| 去重后节点 | 28856 |
| TCP 可达 | 3000 |
| 真实可用 | 395 |
| Verified 输出 | 44 |
| Global 输出 | 300 |
| All 输出 | 28856 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.6 |
| geo | 1.7 |
| tcp | 89.1 |
| probe | 98.6 |
| real_test | 78.2 |
| china_check | 33.2 |
| write_verified | 0.0 |
| generate | 15.0 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 46612 |
| vmess | 17823 |
| shadowsocks | 9873 |
| trojan | 4321 |
| hysteria2 | 1627 |
| shadowsocksr | 144 |
| http | 128 |
| socks | 74 |
| anytls | 50 |
| tuic | 26 |
| hysteria | 23 |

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
| 97.31 | vless | 239.9 | 5.6 | 22.22 | 14.79 | 9.9 | 12.32 | 18.38 | Au1rxx-base64 | 38.145.220.193 |
| 96.15 | vless | 258.7 | 0.5 | 21.79 | 14.98 | 9.55 | 12.32 | 18.38 | Au1rxx-base64 | 18.144.176.31 |
| 93.49 | vless | 285.2 | 1.2 | 21.18 | 14.96 | 7.82 | 12.32 | 18.38 | Au1rxx-base64 | 154.40.137.87 |
| 93.23 | vless | 290.3 | 1.9 | 21.06 | 14.93 | 9.38 | 12.32 | 18.38 | Au1rxx-base64 | 172.236.241.130 |
| 92.69 | hysteria2 | 376.8 | 1.1 | 19.06 | 14.96 | 9.56 | 12.75 | 18.38 | Au1rxx-base64 | 172.87.24.53 |
| 92.68 | hysteria2 | 341.7 | 2.3 | 19.87 | 14.91 | 9.42 | 12.75 | 18.38 | Au1rxx-base64 | 173.249.207.119 |
| 92.28 | shadowsocks | 272.5 | 5.7 | 21.47 | 14.78 | 10.0 | 12.15 | 18.38 | Au1rxx-base64 | 137.184.89.151 |
| 90.95 | vless | 339.8 | 2.0 | 19.91 | 14.92 | 9.4 | 12.32 | 18.38 | Au1rxx-base64 | 74.208.55.79 |
| 90.33 | vless | 366.8 | 5.6 | 19.29 | 14.79 | 10.0 | 12.32 | 18.38 | Au1rxx-base64 | 38.125.120.177 |
| 89.68 | shadowsocks | 297.6 | 2.6 | 20.89 | 14.9 | 9.39 | 12.15 | 18.38 | Au1rxx-base64 | 108.181.88.2 |
| 89.54 | vless | 345.9 | 5.6 | 19.77 | 14.79 | 8.18 | 12.32 | 18.38 | Au1rxx-base64 | 172.235.32.253 |
| 89.11 | vless | 355.0 | 2.4 | 19.56 | 14.91 | 7.72 | 12.32 | 18.38 | Au1rxx-base64 | 172.235.50.209 |
| 88.32 | hysteria2 | 262.7 | 8.6 | 21.7 | 14.68 | 1.81 | 12.75 | 18.38 | Au1rxx-base64 | 66.94.121.46 |
| 87.58 | vless | 354.7 | 1.8 | 19.57 | 14.93 | 7.4 | 12.32 | 18.38 | Au1rxx-base64 | 38.83.114.83 |
| 87.46 | vless | 388.9 | 7.1 | 18.78 | 14.74 | 9.43 | 12.32 | 18.38 | Au1rxx-base64 | 172.235.51.71 |
| 87.36 | shadowsocks | 275.0 | 2.5 | 21.41 | 14.91 | 7.67 | 12.15 | 18.38 | Au1rxx-base64 | 173.244.56.9 |
| 87.2 | shadowsocks | 332.9 | 7.2 | 20.07 | 14.73 | 9.99 | 12.15 | 18.38 | Au1rxx-base64 | 169.197.142.68 |
| 86.49 | http | 323.0 | 2.0 | 20.3 | 14.93 | 0.0 | 14.32 | 19.44 | ermaozi | 172.64.69.89 |
| 86.36 | shadowsocks | 370.6 | 1.8 | 19.2 | 14.93 | 9.86 | 12.15 | 18.38 | Au1rxx-base64 | 172.111.36.123 |
| 86.35 | shadowsocks | 384.0 | 1.0 | 18.89 | 14.96 | 9.86 | 12.15 | 18.38 | Au1rxx-base64 | 38.22.17.219 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.97 | 1.0 | 20 | 392 | prefer |
| Au1rxx-base64 | 0.907 | 0.842 | 259 | 1708 | prefer |
| Surfboard-tg-mixed | 0.873 | 0.797 | 182 | 8322 | prefer |
| mheidari-all | 0.541 | 0.474 | 19 | 15673 | observe |
| tg-LonUp_M | 0.365 | 1.0 | 3 | 165 | observe |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6752 | observe |
| tg-oneclickvpnkeys | 0.314 | 1.0 | 2 | 73 | observe |
| ermaozi-get_subscribe | 0.282 | 0.667 | 3 | 335 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4818 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12899 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5388 | observe |
| barry-far-vless | 0.255 | None | 0 | 5600 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4517 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 54 |
| speed | TimeoutError | - | 7 |
| 204 | ProxyError | - | 6 |
| 204 | TimeoutError | - | 5 |
| cn-block | ClientOSError | - | 5 |
| 204 | ClientOSError | - | 4 |
| cn-block | TimeoutError | - | 3 |
| speed | ClientOSError | - | 3 |
| cn-block | ProxyError | - | 1 |
| geo | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 39 | 44 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
