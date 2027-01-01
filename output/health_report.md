# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2027-01-01 20:10:19 |
| 运行耗时 | 396.6s |
| 订阅源总数 | 86 |
| 健康订阅源 | 85 |
| 原始节点 | 77461 |
| 去重后节点 | 29372 |
| TCP 可达 | 3000 |
| 真实可用 | 1184 |
| Verified 输出 | 52 |
| Global 输出 | 300 |
| All 输出 | 29372 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 10.8 |
| geo | 1.5 |
| tcp | 62.1 |
| probe | 99.4 |
| real_test | 180.3 |
| china_check | 26.8 |
| generate | 15.8 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 43577 |
| vmess | 15587 |
| shadowsocks | 13033 |
| trojan | 3064 |
| hysteria2 | 1385 |
| http | 500 |
| shadowsocksr | 200 |
| tuic | 31 |
| hysteria | 30 |
| socks | 30 |
| anytls | 24 |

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
| 101.24 | vless | 195.3 | 3.8 | 23.26 | 14.86 | 8.83 | 14.29 | 20.0 | Au1rxx-base64 | 185.116.173.16 |
| 98.99 | vless | 260.4 | 1.9 | 21.75 | 14.93 | 8.65 | 14.29 | 20.0 | Au1rxx-base64 | 95.215.201.7 |
| 97.12 | shadowsocks | 241.3 | 1.5 | 22.19 | 14.95 | 10.0 | 14.48 | 20.0 | mheidari-all | 91.219.212.162 |
| 97.02 | vless | 215.4 | 1.7 | 22.79 | 14.94 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 45.43.206.43 |
| 96.99 | vless | 216.0 | 2.1 | 22.78 | 14.92 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 45.43.206.79 |
| 96.96 | shadowsocks | 233.3 | 1.5 | 22.38 | 14.94 | 9.66 | 14.48 | 20.0 | mheidari-all | 167.88.61.119 |
| 96.88 | shadowsocks | 180.9 | 9.4 | 23.59 | 14.65 | 9.66 | 14.48 | 20.0 | mheidari-all | 167.88.61.143 |
| 96.75 | vless | 216.1 | 8.7 | 22.78 | 14.68 | 10.0 | 14.29 | 20.0 | mheidari-all | 45.43.206.52 |
| 96.73 | shadowsocks | 243.3 | 10.7 | 22.15 | 14.6 | 10.0 | 14.48 | 20.0 | mheidari-all | 95.215.201.18 |
| 96.58 | shadowsocks | 260.6 | 3.6 | 21.74 | 14.86 | 10.0 | 14.48 | 20.0 | mheidari-all | 91.219.212.186 |
| 96.55 | vless | 187.1 | 0.5 | 23.45 | 14.98 | 8.83 | 14.29 | 20.0 | Au1rxx-base64 | 45.86.49.16 |
| 96.52 | vless | 184.9 | 2.2 | 23.5 | 14.92 | 8.81 | 14.29 | 20.0 | Au1rxx-base64 | 176.126.192.16 |
| 96.52 | vless | 188.5 | 0.1 | 23.41 | 15.0 | 8.82 | 14.29 | 20.0 | Au1rxx-base64 | 176.116.34.7 |
| 96.51 | vless | 186.7 | 1.6 | 23.45 | 14.94 | 8.83 | 14.29 | 20.0 | Au1rxx-base64 | 45.86.49.7 |
| 96.51 | vless | 188.0 | 1.1 | 23.43 | 14.96 | 8.83 | 14.29 | 20.0 | Au1rxx-base64 | 172.252.128.25 |
| 96.45 | vless | 186.7 | 4.0 | 23.46 | 14.85 | 8.85 | 14.29 | 20.0 | Au1rxx-base64 | 172.252.128.7 |
| 96.45 | vless | 190.6 | 0.5 | 23.36 | 14.98 | 8.82 | 14.29 | 20.0 | Au1rxx-base64 | 45.43.192.88 |
| 96.32 | vless | 192.9 | 3.2 | 23.31 | 14.88 | 8.84 | 14.29 | 20.0 | Au1rxx-base64 | 45.43.192.43 |
| 96.3 | vless | 192.9 | 3.1 | 23.31 | 14.88 | 8.82 | 14.29 | 20.0 | Au1rxx-base64 | 176.126.194.7 |
| 96.28 | vless | 196.3 | 1.7 | 23.23 | 14.94 | 8.82 | 14.29 | 20.0 | Au1rxx-base64 | 185.122.130.16 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.692 | 0.613 | 617 | 1995 | observe |
| mheidari-all | 0.576 | 0.496 | 1567 | 21367 | observe |
| Surfboard-tg-mixed | 0.569 | 0.488 | 43 | 6374 | observe |
| ermaozi-get_subscribe | 0.406 | 0.714 | 7 | 534 | observe |
| SoliSpirit-all | 0.335 | 1.0 | 1 | 8912 | observe |
| tg-oneclickvpnkeys | 0.313 | 1.0 | 2 | 44 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4862 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1995 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 3817 | observe |
| barry-far-vless | 0.255 | None | 0 | 4000 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4445 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6732 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| speed | status | 403 | 1007 |
| test_one_timeout | 15.0s | - | 70 |
| 204 | ProxyError | - | 14 |
| speed | TimeoutError | - | 8 |
| 204 | TimeoutError | - | 3 |
| 204 | ClientOSError | - | 2 |
| geo | ProxyError | - | 2 |
| speed | ClientOSError | - | 1 |
| speed | ProxyError | - | 1 |
| speed | ProxyConnectionError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | True | 52 | 14 | 0.5 |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
