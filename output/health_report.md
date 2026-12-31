# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-31 20:05:55 |
| 运行耗时 | 357.4s |
| 订阅源总数 | 86 |
| 健康订阅源 | 86 |
| 原始节点 | 78402 |
| 去重后节点 | 27969 |
| TCP 可达 | 3000 |
| 真实可用 | 277 |
| Verified 输出 | 59 |
| Global 输出 | 277 |
| All 输出 | 27969 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.4 |
| geo | 26.1 |
| tcp | 58.0 |
| probe | 70.7 |
| real_test | 154.1 |
| china_check | 34.0 |
| generate | 9.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 44611 |
| vmess | 15287 |
| shadowsocks | 13076 |
| trojan | 3200 |
| hysteria2 | 1330 |
| http | 582 |
| shadowsocksr | 196 |
| socks | 44 |
| hysteria | 36 |
| tuic | 23 |
| anytls | 17 |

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
| 102.74 | vless | 185.0 | 2.5 | 23.49 | 14.91 | 9.77 | 14.57 | 20.0 | Au1rxx-base64 | 45.86.50.7 |
| 101.76 | vless | 224.2 | 3.3 | 22.59 | 14.88 | 9.76 | 14.57 | 20.0 | Au1rxx-base64 | 185.116.173.16 |
| 98.85 | shadowsocks | 175.0 | 1.1 | 23.73 | 14.96 | 10.0 | 14.66 | 20.0 | mheidari-all | 45.86.50.9 |
| 97.46 | vless | 159.1 | 2.0 | 24.09 | 14.92 | 10.0 | 14.57 | 20.0 | mheidari-all | 68.233.32.21 |
| 96.33 | vless | 292.8 | 5.0 | 21.0 | 14.81 | 9.76 | 14.57 | 20.0 | Au1rxx-base64 | 45.86.48.16 |
| 96.21 | vless | 470.1 | 0.9 | 16.9 | 14.97 | 9.77 | 14.57 | 20.0 | Au1rxx-base64 | 15.204.106.176 |
| 96.19 | shadowsocks | 219.6 | 2.2 | 22.69 | 14.92 | 10.0 | 14.66 | 20.0 | mheidari-all | 37.120.147.10 |
| 96.03 | vless | 313.8 | 1.6 | 20.51 | 14.94 | 9.76 | 14.57 | 20.0 | Au1rxx-base64 | 185.116.172.7 |
| 95.77 | shadowsocks | 281.5 | 7.0 | 21.26 | 14.74 | 9.61 | 14.66 | 20.0 | Au1rxx-base64 | 169.150.221.193 |
| 95.67 | vless | 299.9 | 3.6 | 20.84 | 14.87 | 9.76 | 14.57 | 20.0 | Au1rxx-base64 | 95.215.201.7 |
| 95.39 | shadowsocks | 226.5 | 2.4 | 22.53 | 14.91 | 10.0 | 14.66 | 20.0 | mheidari-all | 91.219.212.186 |
| 94.92 | shadowsocks | 224.0 | 1.6 | 22.59 | 14.94 | 10.0 | 14.66 | 20.0 | mheidari-all | 91.219.212.162 |
| 93.75 | shadowsocks | 297.8 | 9.6 | 20.88 | 14.64 | 10.0 | 14.66 | 20.0 | mheidari-all | 95.215.201.18 |
| 93.69 | shadowsocks | 387.4 | 0.3 | 18.81 | 14.99 | 9.73 | 14.66 | 20.0 | Au1rxx-base64 | 15.204.106.167 |
| 93.34 | vless | 424.2 | 35.4 | 17.96 | 13.67 | 10.0 | 14.57 | 20.0 | Au1rxx-base64 | 172.233.137.94 |
| 93.22 | vless | 379.9 | 1.0 | 18.98 | 14.96 | 9.75 | 14.57 | 20.0 | Au1rxx-base64 | 173.249.164.25 |
| 92.64 | shadowsocks | 283.7 | 36.7 | 21.21 | 13.62 | 10.0 | 14.66 | 20.0 | mheidari-all | 45.86.48.18 |
| 92.4 | vless | 360.3 | 7.2 | 19.44 | 14.73 | 10.0 | 14.57 | 20.0 | mheidari-all | 38.114.121.13 |
| 92.35 | shadowsocks | 282.8 | 9.6 | 21.23 | 14.64 | 8.32 | 14.66 | 20.0 | Surfboard-tg-mixed | 167.88.61.119 |
| 92.31 | shadowsocks | 301.6 | 3.0 | 20.8 | 14.89 | 10.0 | 14.66 | 20.0 | mheidari-all | 66.163.114.236 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4935 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1995 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 8969 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4509 | observe |
| barry-far-vless | 0.255 | None | 0 | 4695 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4438 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| mheidari-all | 0.24 | 0.16 | 1294 | 19539 | downweight |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| xiaoji235-airport-v2ray-all | 0.207 | 0.0 | 1 | 6732 | observe |
| ermaozi-get_subscribe | 0.204 | 0.25 | 8 | 525 | downweight |
| lorenzazy7kenyon-clash | 0.197 | None | 0 | 561 | observe |
| lorenzazy7kenyon-v2ray-base64 | 0.197 | None | 0 | 561 | observe |
| barry-far-Sub2 | 0.195 | None | 0 | 498 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| speed | status | 403 | 1957 |
| test_one_timeout | 15.0s | - | 63 |
| 204 | ClientOSError | - | 5 |
| 204 | ProxyError | - | 4 |
| 204 | TimeoutError | - | 3 |
| geo | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | True | 59 | 6 | 0.5 |
| global | False | 300 | 277 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
