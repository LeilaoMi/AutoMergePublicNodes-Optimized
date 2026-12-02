# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-02 03:07:31 |
| 运行耗时 | 290.7s |
| 订阅源总数 | 107 |
| 健康订阅源 | 85 |
| 原始节点 | 79271 |
| 去重后节点 | 28083 |
| TCP 可达 | 3000 |
| 真实可用 | 583 |
| Verified 输出 | 47 |
| Global 输出 | 300 |
| All 输出 | 28083 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.6 |
| geo | 1.3 |
| tcp | 81.5 |
| probe | 87.9 |
| real_test | 74.5 |
| china_check | 27.6 |
| write_verified | 0.0 |
| generate | 12.3 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 47060 |
| vmess | 16036 |
| shadowsocks | 9500 |
| trojan | 4136 |
| hysteria2 | 2132 |
| shadowsocksr | 140 |
| http | 132 |
| socks | 51 |
| anytls | 39 |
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
| 93.02 | shadowsocks | 221.7 | 5.2 | 22.65 | 14.81 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 149.40.57.133 |
| 92.81 | shadowsocks | 231.4 | 4.6 | 22.42 | 14.83 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 149.40.57.135 |
| 92.43 | shadowsocks | 272.9 | 2.3 | 21.46 | 14.91 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 156.146.38.170 |
| 92.04 | shadowsocks | 270.9 | 0.9 | 21.51 | 14.97 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 45.86.51.18 |
| 92.03 | shadowsocks | 269.1 | 2.2 | 21.55 | 14.92 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 185.230.230.18 |
| 91.74 | shadowsocks | 263.1 | 3.4 | 21.69 | 14.87 | 9.12 | 13.02 | 17.04 | Au1rxx-base64 | 37.19.198.243 |
| 91.07 | shadowsocks | 260.4 | 2.9 | 21.75 | 14.89 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 38.64.138.135 |
| 91.07 | shadowsocks | 270.4 | 27.1 | 21.52 | 13.99 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 193.151.160.9 |
| 90.45 | shadowsocks | 282.4 | 1.3 | 21.24 | 14.95 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 38.91.100.39 |
| 90.04 | shadowsocks | 345.7 | 7.0 | 19.78 | 14.74 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 38.128.66.32 |
| 89.99 | shadowsocks | 323.2 | 5.4 | 20.3 | 14.8 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 156.146.38.168 |
| 89.87 | shadowsocks | 371.5 | 2.9 | 19.18 | 14.89 | 9.75 | 13.02 | 17.04 | Au1rxx-base64 | 108.181.133.138 |
| 89.71 | vless | 307.2 | 4.4 | 20.67 | 14.84 | 9.7 | 10.58 | 17.04 | Au1rxx-base64 | 167.17.69.171 |
| 89.64 | shadowsocks | 336.3 | 0.8 | 19.99 | 14.97 | 9.12 | 13.02 | 17.04 | Au1rxx-base64 | 162.251.62.31 |
| 89.32 | vless | 228.5 | 0.8 | 22.49 | 14.97 | 9.24 | 10.58 | 17.04 | Au1rxx-base64 | 149.40.57.135 |
| 89.11 | shadowsocks | 266.4 | 0.5 | 21.61 | 14.98 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 172.111.38.72 |
| 89.02 | shadowsocks | 398.6 | 2.4 | 18.55 | 14.91 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 15.204.246.111 |
| 88.93 | shadowsocks | 274.9 | 5.0 | 21.41 | 14.81 | 9.23 | 13.02 | 17.04 | Au1rxx-base64 | 66.163.125.120 |
| 88.58 | shadowsocks | 275.0 | 2.3 | 21.41 | 14.92 | 7.02 | 13.02 | 17.04 | Au1rxx-base64 | 38.91.107.57 |
| 87.85 | shadowsocks | 283.8 | 9.2 | 21.21 | 14.65 | 10.0 | 13.02 | 17.04 | Au1rxx-base64 | 95.215.201.18 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.993 | 0.92 | 264 | 1890 | prefer |
| ermaozi | 0.987 | 1.0 | 30 | 466 | prefer |
| Surfboard-tg-mixed | 0.946 | 0.869 | 274 | 8032 | prefer |
| mheidari-all | 0.792 | 0.716 | 102 | 15274 | prefer |
| xiaoji235-airport-v2ray-all | 0.287 | 0.5 | 2 | 6752 | observe |
| tg-oneclickvpnkeys | 0.259 | 1.0 | 1 | 92 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4883 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 11947 | observe |
| barry-far-vless | 0.255 | None | 0 | 5652 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4461 | observe |
| Au1rxx-clash | 0.251 | None | 0 | 1890 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 59 |
| speed | ClientOSError | - | 8 |
| geo | ClientOSError | - | 5 |
| 204 | ClientOSError | - | 3 |
| speed | TimeoutError | - | 3 |
| 204 | ProxyError | - | 3 |
| cn-block | ClientOSError | - | 2 |
| cn-block | TimeoutError | - | 2 |
| 204 | TimeoutError | - | 2 |
| geo | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 55 | 47 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
