# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-09 11:45:49 |
| 运行耗时 | 284.9s |
| 订阅源总数 | 107 |
| 健康订阅源 | 87 |
| 原始节点 | 78873 |
| 去重后节点 | 28415 |
| TCP 可达 | 3000 |
| 真实可用 | 365 |
| Verified 输出 | 60 |
| Global 输出 | 300 |
| All 输出 | 28415 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.1 |
| geo | 1.4 |
| tcp | 76.1 |
| probe | 71.4 |
| real_test | 87.9 |
| china_check | 33.5 |
| write_verified | 0.0 |
| generate | 9.6 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45620 |
| vmess | 17302 |
| shadowsocks | 9551 |
| trojan | 4155 |
| hysteria2 | 1753 |
| http | 149 |
| shadowsocksr | 144 |
| socks | 106 |
| anytls | 51 |
| hysteria | 26 |
| tuic | 16 |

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
| 95.94 | vless | 233.4 | 0.9 | 22.37 | 14.97 | 9.83 | 10.31 | 18.46 | Au1rxx-base64 | 18.144.176.31 |
| 91.74 | shadowsocks | 254.3 | 1.5 | 21.89 | 14.95 | 9.77 | 11.17 | 18.46 | Au1rxx-base64 | 137.184.89.151 |
| 91.39 | vless | 276.0 | 0.2 | 21.39 | 14.99 | 9.75 | 10.31 | 18.46 | Au1rxx-base64 | 38.145.220.193 |
| 91.26 | hysteria2 | 232.6 | 1.0 | 22.39 | 14.96 | 8.85 | 13.42 | 18.46 | Au1rxx-base64 | 64.83.0.161 |
| 90.25 | vless | 284.5 | 3.7 | 21.19 | 14.86 | 9.59 | 10.31 | 18.46 | Au1rxx-base64 | 172.235.50.209 |
| 90.18 | vless | 435.8 | 0.6 | 17.69 | 14.98 | 9.7 | 10.31 | 18.46 | Au1rxx-base64 | 192.255.149.219 |
| 89.83 | vless | 385.7 | 0.8 | 18.85 | 14.97 | 9.63 | 10.31 | 18.46 | Au1rxx-base64 | 172.235.32.253 |
| 89.79 | vless | 296.5 | 0.8 | 20.91 | 14.97 | 9.17 | 10.31 | 18.46 | Au1rxx-base64 | 172.233.129.172 |
| 89.56 | shadowsocks | 301.7 | 4.4 | 20.8 | 14.83 | 9.68 | 11.17 | 18.46 | Au1rxx-base64 | 23.150.152.38 |
| 88.87 | shadowsocks | 266.0 | 1.1 | 21.62 | 14.96 | 9.65 | 11.17 | 18.46 | Au1rxx-base64 | 95.215.201.18 |
| 88.31 | shadowsocks | 260.9 | 0.5 | 21.74 | 14.98 | 8.7 | 11.17 | 18.46 | Au1rxx-base64 | 108.181.9.202 |
| 87.68 | hysteria2 | 464.8 | 2.1 | 17.02 | 14.92 | 6.53 | 13.42 | 18.46 | Au1rxx-base64 | 172.87.24.53 |
| 87.23 | vless | 357.1 | 3.5 | 19.51 | 14.87 | 9.38 | 10.31 | 18.46 | Au1rxx-base64 | 38.128.66.32 |
| 85.84 | http | 234.2 | 0.2 | 22.36 | 14.99 | 0.0 | 14.25 | 16.74 | ermaozi | 172.64.69.89 |
| 85.33 | shadowsocks | 246.2 | 2.5 | 22.08 | 14.91 | 9.44 | 11.17 | 18.46 | Au1rxx-base64 | 169.197.142.68 |
| 85.22 | vless | 423.6 | 1.1 | 17.97 | 14.96 | 9.31 | 10.31 | 18.46 | Au1rxx-base64 | 169.40.42.89 |
| 84.77 | shadowsocks | 334.6 | 0.9 | 20.03 | 14.97 | 9.36 | 11.17 | 18.46 | Au1rxx-base64 | 216.106.178.169 |
| 84.7 | shadowsocks | 324.7 | 1.2 | 20.26 | 14.95 | 9.42 | 11.17 | 18.46 | Au1rxx-base64 | 67.220.73.178 |
| 84.14 | vless | 429.4 | 0.5 | 17.84 | 14.98 | 8.87 | 10.31 | 18.46 | Au1rxx-base64 | 38.91.101.135 |
| 83.99 | vless | 427.9 | 4.6 | 17.87 | 14.83 | 8.88 | 10.31 | 18.46 | Au1rxx-base64 | 38.121.43.102 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.967 | 0.974 | 38 | 429 | prefer |
| Au1rxx-base64 | 0.92 | 0.851 | 261 | 1810 | prefer |
| Surfboard-tg-mixed | 0.749 | 0.923 | 13 | 8175 | prefer |
| mheidari-all | 0.607 | 0.527 | 186 | 15103 | observe |
| tg-oneclickvpnkeys | 0.316 | 1.0 | 2 | 114 | observe |
| tg-LonUp_M | 0.275 | 0.667 | 3 | 167 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4804 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3997 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12085 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5317 | observe |
| barry-far-vless | 0.255 | None | 0 | 5531 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4427 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6752 | observe |
| Au1rxx-clash | 0.247 | None | 0 | 1810 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 87 |
| 204 | ProxyError | - | 14 |
| cn-block | ClientOSError | - | 9 |
| speed | TimeoutError | - | 5 |
| 204 | TimeoutError | - | 4 |
| speed | ClientOSError | - | 4 |
| cn-block | TimeoutError | - | 4 |
| cn-block | ProxyError | - | 2 |
| 204 | ClientOSError | - | 1 |
| geo | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 43 | 60 | - |
| global | False | 263 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
