# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-10 23:12:25 |
| 运行耗时 | 321.4s |
| 订阅源总数 | 107 |
| 健康订阅源 | 86 |
| 原始节点 | 79717 |
| 去重后节点 | 28801 |
| TCP 可达 | 3000 |
| 真实可用 | 491 |
| Verified 输出 | 30 |
| Global 输出 | 300 |
| All 输出 | 28801 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 7.4 |
| geo | 1.5 |
| tcp | 82.8 |
| probe | 96.3 |
| real_test | 79.1 |
| china_check | 38.3 |
| write_verified | 0.0 |
| generate | 16.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 46511 |
| vmess | 17239 |
| shadowsocks | 9688 |
| trojan | 4057 |
| hysteria2 | 1798 |
| shadowsocksr | 141 |
| http | 116 |
| socks | 87 |
| anytls | 40 |
| hysteria | 24 |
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
| 97.47 | hysteria2 | 274.1 | 1.9 | 21.43 | 14.93 | 8.41 | 14.4 | 19.4 | Au1rxx-base64 | 172.87.24.53 |
| 96.91 | vless | 212.2 | 3.5 | 22.87 | 14.87 | 9.05 | 10.72 | 19.4 | Au1rxx-base64 | 192.255.149.219 |
| 96.58 | vless | 219.9 | 7.6 | 22.69 | 14.72 | 9.05 | 10.72 | 19.4 | Au1rxx-base64 | 172.235.32.253 |
| 96.56 | vless | 227.3 | 3.6 | 22.52 | 14.86 | 9.06 | 10.72 | 19.4 | Au1rxx-base64 | 18.144.176.31 |
| 96.4 | hysteria2 | 238.7 | 0.6 | 22.25 | 14.98 | 6.37 | 14.4 | 19.4 | Au1rxx-base64 | 66.94.121.46 |
| 95.35 | vless | 276.3 | 5.3 | 21.38 | 14.8 | 9.05 | 10.72 | 19.4 | Au1rxx-base64 | 172.236.241.130 |
| 95.2 | vless | 267.3 | 14.9 | 21.59 | 14.44 | 9.05 | 10.72 | 19.4 | Au1rxx-base64 | 38.145.220.193 |
| 94.93 | vless | 283.3 | 12.3 | 21.22 | 14.54 | 9.05 | 10.72 | 19.4 | Au1rxx-base64 | 172.235.51.71 |
| 94.68 | shadowsocks | 245.6 | 2.1 | 22.09 | 14.92 | 9.05 | 13.22 | 19.4 | Au1rxx-base64 | 108.181.9.202 |
| 93.7 | vless | 219.9 | 3.8 | 22.69 | 14.86 | 9.03 | 10.72 | 19.4 | Au1rxx-base64 | 142.111.17.243 |
| 93.02 | shadowsocks | 262.7 | 10.3 | 21.7 | 14.61 | 8.59 | 13.22 | 19.4 | Au1rxx-base64 | 169.197.142.68 |
| 92.59 | shadowsocks | 240.4 | 4.5 | 22.21 | 14.83 | 9.01 | 13.22 | 19.4 | Au1rxx-base64 | 173.244.56.6 |
| 91.87 | vless | 201.3 | 10.6 | 23.12 | 14.6 | 9.03 | 10.72 | 19.4 | Au1rxx-base64 | 38.76.150.25 |
| 90.85 | vless | 215.0 | 0.4 | 22.8 | 14.98 | 7.95 | 10.72 | 19.4 | Au1rxx-base64 | 198.44.20.198 |
| 88.62 | shadowsocks | 239.8 | 14.2 | 22.23 | 14.47 | 8.92 | 13.22 | 19.4 | Au1rxx-base64 | 173.244.56.9 |
| 87.44 | vless | 357.7 | 7.3 | 19.5 | 14.73 | 8.66 | 10.72 | 19.4 | Au1rxx-base64 | 154.40.137.87 |
| 86.39 | shadowsocks | 317.0 | 3.0 | 20.44 | 14.89 | 6.78 | 13.22 | 19.4 | Au1rxx-base64 | 108.181.88.2 |
| 85.56 | shadowsocks | 387.0 | 13.4 | 18.82 | 14.5 | 8.59 | 13.22 | 19.4 | Au1rxx-base64 | 216.106.178.169 |
| 85.47 | shadowsocks | 366.7 | 0.3 | 19.29 | 14.99 | 8.38 | 13.22 | 19.4 | Au1rxx-base64 | 149.40.57.133 |
| 85.39 | shadowsocks | 362.0 | 0.4 | 19.4 | 14.99 | 8.49 | 13.22 | 19.4 | Au1rxx-base64 | 38.22.17.214 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 0.982 | 0.915 | 59 | 15473 | prefer |
| Au1rxx-base64 | 0.966 | 0.901 | 222 | 1715 | prefer |
| Surfboard-tg-mixed | 0.9 | 0.823 | 254 | 8288 | prefer |
| zhangkai | 0.856 | 1.0 | 17 | 27 | prefer |
| ermaozi-get_subscribe | 0.736 | 1.0 | 13 | 371 | prefer |
| tg-LonUp_M | 0.262 | 1.0 | 1 | 171 | observe |
| tg-oneclickvpnkeys | 0.259 | 1.0 | 1 | 88 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4901 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12728 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5358 | observe |
| barry-far-vless | 0.255 | None | 0 | 5572 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4429 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6752 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 46 |
| 204 | ProxyError | - | 5 |
| 204 | ClientOSError | - | 5 |
| cn-block | TimeoutError | - | 4 |
| 204 | TimeoutError | - | 3 |
| cn-block | ClientOSError | - | 3 |
| speed | TimeoutError | - | 2 |
| speed | ClientOSError | - | 2 |
| geo | TimeoutError | - | 1 |
| cn-block | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 47 | 30 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
