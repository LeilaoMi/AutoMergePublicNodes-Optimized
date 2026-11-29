# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-11-29 07:47:18 |
| 运行耗时 | 334.4s |
| 订阅源总数 | 107 |
| 健康订阅源 | 86 |
| 原始节点 | 77898 |
| 去重后节点 | 26980 |
| TCP 可达 | 3000 |
| 真实可用 | 366 |
| Verified 输出 | 57 |
| Global 输出 | 300 |
| All 输出 | 26980 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 7.1 |
| geo | 1.8 |
| tcp | 80.5 |
| probe | 105.7 |
| real_test | 86.7 |
| china_check | 36.0 |
| write_verified | 0.0 |
| generate | 16.6 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45922 |
| vmess | 15294 |
| shadowsocks | 9527 |
| trojan | 5096 |
| hysteria2 | 1590 |
| shadowsocksr | 148 |
| http | 131 |
| socks | 98 |
| anytls | 47 |
| hysteria | 33 |
| tuic | 12 |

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
| 89.01 | shadowsocks | 241.5 | 1.9 | 22.19 | 14.93 | 10.0 | 10.67 | 15.22 | Au1rxx-base64 | 173.244.56.9 |
| 88.67 | shadowsocks | 236.3 | 0.8 | 22.31 | 14.97 | 10.0 | 10.67 | 15.22 | Au1rxx-base64 | 95.215.201.18 |
| 88.25 | http | 197.7 | 2.3 | 23.2 | 14.91 | 0.0 | 13.7 | 19.44 | ermaozi | 138.199.35.200 |
| 87.19 | hysteria2 | 237.0 | 2.6 | 22.29 | 14.9 | 2.03 | 13.75 | 15.22 | Au1rxx-base64 | 66.94.121.46 |
| 85.37 | http | 325.4 | 0.5 | 20.25 | 14.98 | 0.0 | 13.7 | 19.44 | ermaozi | 38.95.111.226 |
| 85.33 | shadowsocks | 292.9 | 1.1 | 21.0 | 14.96 | 10.0 | 10.67 | 15.22 | Au1rxx-base64 | 156.146.38.170 |
| 84.9 | hysteria2 | 193.6 | 4.0 | 23.3 | 14.85 | 0.0 | 13.75 | 14.1 | mheidari-all | 172.87.24.53 |
| 84.1 | shadowsocks | 336.0 | 0.1 | 20.0 | 14.99 | 10.0 | 10.67 | 15.22 | Au1rxx-base64 | 156.146.38.168 |
| 83.51 | http | 187.4 | 6.4 | 23.44 | 14.76 | 0.0 | 13.7 | 19.44 | ermaozi | 172.64.69.89 |
| 83.12 | socks | 238.5 | 19.9 | 22.26 | 14.25 | 0.0 | 11.67 | 19.44 | ermaozi | 66.253.2.69 |
| 83.06 | http | 202.4 | 4.6 | 23.09 | 14.83 | 0.0 | 13.7 | 19.44 | ermaozi | 138.199.35.219 |
| 80.74 | shadowsocks | 357.2 | 3.9 | 19.51 | 14.85 | 10.0 | 10.67 | 15.22 | Au1rxx-base64 | 37.19.198.243 |
| 80.74 | shadowsocks | 366.0 | 2.0 | 19.31 | 14.92 | 10.0 | 10.67 | 15.22 | Au1rxx-base64 | 37.19.198.244 |
| 80.42 | shadowsocks | 369.6 | 2.2 | 19.22 | 14.92 | 10.0 | 10.67 | 15.22 | Au1rxx-base64 | 37.19.198.236 |
| 80.38 | vless | 217.3 | 2.5 | 22.75 | 14.91 | 0.0 | 8.06 | 14.66 | Surfboard-tg-mixed | 205.186.112.19 |
| 80.31 | vless | 319.3 | 3.5 | 20.39 | 14.87 | 10.0 | 8.06 | 15.22 | Au1rxx-base64 | 15.204.97.214 |
| 80.26 | shadowsocks | 292.3 | 0.9 | 21.01 | 14.97 | 9.76 | 10.67 | 15.22 | Au1rxx-base64 | 149.22.87.240 |
| 80.08 | shadowsocks | 373.8 | 4.5 | 19.12 | 14.83 | 10.0 | 10.67 | 15.22 | Au1rxx-base64 | 185.230.230.18 |
| 79.91 | shadowsocks | 378.6 | 6.3 | 19.01 | 14.77 | 10.0 | 10.67 | 15.22 | Au1rxx-base64 | 45.86.51.18 |
| 79.77 | http | 370.2 | 0.6 | 19.21 | 14.98 | 0.0 | 13.7 | 19.44 | ermaozi | 23.133.176.14 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.986 | 1.0 | 30 | 429 | prefer |
| Surfboard-tg-mixed | 0.789 | 0.711 | 256 | 8292 | prefer |
| Au1rxx-base64 | 0.782 | 0.715 | 137 | 1751 | prefer |
| mheidari-all | 0.767 | 0.691 | 94 | 14042 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6752 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4978 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3999 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 11744 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5426 | observe |
| barry-far-vless | 0.255 | None | 0 | 5647 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4407 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.245 | None | 0 | 1751 | observe |
| ermaozi-get_subscribe | 0.222 | 0.5 | 2 | 362 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 91 |
| speed | ClientOSError | - | 12 |
| 204 | ProxyError | - | 8 |
| cn-block | ClientOSError | - | 7 |
| speed | TimeoutError | - | 7 |
| cn-block | ProxyError | - | 6 |
| cn-block | TimeoutError | - | 6 |
| 204 | ClientOSError | - | 2 |
| geo | ClientOSError | - | 2 |
| geo | TimeoutError | - | 1 |
| 204 | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 58 | 57 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
