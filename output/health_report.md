# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-06 07:53:39 |
| 运行耗时 | 311.3s |
| 订阅源总数 | 107 |
| 健康订阅源 | 86 |
| 原始节点 | 78963 |
| 去重后节点 | 28036 |
| TCP 可达 | 3000 |
| 真实可用 | 367 |
| Verified 输出 | 113 |
| Global 输出 | 300 |
| All 输出 | 28036 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.9 |
| geo | 1.5 |
| tcp | 82.5 |
| probe | 96.3 |
| real_test | 76.9 |
| china_check | 32.1 |
| write_verified | 0.1 |
| generate | 15.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45426 |
| vmess | 16899 |
| shadowsocks | 9677 |
| trojan | 4651 |
| hysteria2 | 1802 |
| http | 185 |
| shadowsocksr | 145 |
| socks | 84 |
| anytls | 39 |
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
| 97.59 | vless | 189.8 | 1.3 | 23.38 | 14.95 | 10.0 | 11.04 | 18.22 | Au1rxx-base64 | 67.209.184.133 |
| 97.43 | vless | 189.4 | 5.9 | 23.39 | 14.78 | 10.0 | 11.04 | 18.22 | Au1rxx-base64 | 18.144.176.31 |
| 97.32 | vless | 203.2 | 0.2 | 23.07 | 14.99 | 10.0 | 11.04 | 18.22 | Au1rxx-base64 | 172.235.50.209 |
| 96.41 | vless | 197.9 | 1.4 | 23.2 | 14.95 | 10.0 | 11.04 | 18.22 | Au1rxx-base64 | 192.255.149.219 |
| 95.46 | vless | 269.8 | 0.6 | 21.53 | 14.98 | 9.69 | 11.04 | 18.22 | Au1rxx-base64 | 172.235.32.253 |
| 95.3 | trojan | 195.4 | 4.8 | 23.26 | 14.82 | 10.0 | 13.5 | 18.22 | Au1rxx-base64 | 176.122.173.224 |
| 94.67 | vless | 306.1 | 7.5 | 20.69 | 14.72 | 10.0 | 11.04 | 18.22 | Au1rxx-base64 | 172.235.51.71 |
| 94.5 | shadowsocks | 187.0 | 14.7 | 23.45 | 14.45 | 10.0 | 12.88 | 18.22 | Au1rxx-base64 | 137.184.89.151 |
| 93.49 | vless | 196.4 | 0.1 | 23.23 | 15.0 | 10.0 | 11.04 | 18.22 | Au1rxx-base64 | 144.34.171.49 |
| 93.44 | shadowsocks | 252.1 | 2.7 | 21.94 | 14.9 | 10.0 | 12.88 | 18.22 | Au1rxx-base64 | 23.150.152.38 |
| 93.19 | shadowsocks | 248.7 | 1.4 | 22.02 | 14.95 | 9.12 | 12.88 | 18.22 | Au1rxx-base64 | 108.181.9.202 |
| 92.71 | vless | 294.5 | 0.2 | 20.96 | 14.99 | 10.0 | 11.04 | 18.22 | Au1rxx-base64 | 216.106.185.158 |
| 92.23 | shadowsocks | 273.9 | 21.5 | 21.44 | 14.19 | 10.0 | 12.88 | 18.22 | Au1rxx-base64 | 169.197.142.68 |
| 91.64 | hysteria2 | 244.7 | 49.8 | 22.11 | 13.13 | 9.18 | 10.0 | 18.22 | Au1rxx-base64 | 66.94.121.46 |
| 88.32 | vless | 331.7 | 1.1 | 20.1 | 14.96 | 10.0 | 11.04 | 18.22 | Au1rxx-base64 | 198.46.152.61 |
| 88.0 | shadowsocks | 231.6 | 40.5 | 22.42 | 13.48 | 10.0 | 12.88 | 18.22 | Au1rxx-base64 | 173.244.56.6 |
| 87.7 | shadowsocks | 281.9 | 4.1 | 21.25 | 14.85 | 10.0 | 12.88 | 18.22 | Au1rxx-base64 | 38.143.66.146 |
| 87.41 | http | 192.7 | 0.6 | 23.32 | 14.98 | 0.0 | 14.21 | 17.4 | ermaozi | 172.64.68.89 |
| 87.28 | http | 197.7 | 0.9 | 23.2 | 14.97 | 0.0 | 14.21 | 17.4 | ermaozi | 172.64.69.89 |
| 87.23 | hysteria2 | 231.5 | 2.1 | 22.42 | 14.92 | 8.56 | 10.0 | 18.22 | Au1rxx-base64 | 209.33.171.73 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.971 | 0.974 | 39 | 501 | prefer |
| Au1rxx-base64 | 0.937 | 0.871 | 255 | 1729 | prefer |
| mheidari-all | 0.629 | 0.55 | 191 | 14828 | observe |
| ermaozi-get_subscribe | 0.375 | 1.0 | 3 | 431 | observe |
| tg-oneclickvpnkeys | 0.362 | 1.0 | 3 | 93 | observe |
| Surfboard-tg-vless | 0.287 | 0.5 | 2 | 5438 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4657 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3999 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 11948 | observe |
| Surfboard-tg-mixed | 0.255 | None | 0 | 8311 | observe |
| barry-far-vless | 0.255 | None | 0 | 5652 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4449 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.244 | None | 0 | 1729 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 70 |
| geo | ClientOSError | - | 14 |
| 204 | TimeoutError | - | 6 |
| 204 | ProxyError | - | 6 |
| speed | ClientOSError | - | 6 |
| cn-block | ClientOSError | - | 5 |
| speed | TimeoutError | - | 4 |
| 204 | ClientOSError | - | 3 |
| geo | ProxyError | - | 3 |
| cn-block | ProxyError | - | 2 |
| cn-block | TimeoutError | - | 1 |
| speed | ClientPayloadError | - | 1 |
| geo | status | 403 | 1 |
| speed | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 63 | 113 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
