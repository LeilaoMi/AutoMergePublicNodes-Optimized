# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-12 09:50:23 |
| 运行耗时 | 299.8s |
| 订阅源总数 | 107 |
| 健康订阅源 | 87 |
| 原始节点 | 79238 |
| 去重后节点 | 28302 |
| TCP 可达 | 3000 |
| 真实可用 | 342 |
| Verified 输出 | 36 |
| Global 输出 | 300 |
| All 输出 | 28302 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.9 |
| geo | 1.5 |
| tcp | 82.4 |
| probe | 96.2 |
| real_test | 73.3 |
| china_check | 24.2 |
| write_verified | 0.0 |
| generate | 15.2 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45801 |
| vmess | 17707 |
| shadowsocks | 9882 |
| trojan | 3968 |
| hysteria2 | 1488 |
| shadowsocksr | 150 |
| http | 91 |
| socks | 65 |
| anytls | 47 |
| hysteria | 23 |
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
| 89.16 | shadowsocks | 255.0 | 0.3 | 21.87 | 14.99 | 10.0 | 13.08 | 13.72 | Au1rxx-base64 | 185.215.132.9 |
| 88.48 | shadowsocks | 284.8 | 0.2 | 21.19 | 14.99 | 10.0 | 13.08 | 13.72 | Au1rxx-base64 | 193.151.160.9 |
| 88.24 | shadowsocks | 237.4 | 1.9 | 22.28 | 14.93 | 8.73 | 13.08 | 13.72 | Au1rxx-base64 | 172.111.38.72 |
| 88.02 | shadowsocks | 293.4 | 4.9 | 20.99 | 14.82 | 10.0 | 13.08 | 13.72 | Au1rxx-base64 | 38.91.107.57 |
| 87.61 | shadowsocks | 259.8 | 1.1 | 21.76 | 14.96 | 8.59 | 13.08 | 13.72 | Au1rxx-base64 | 38.121.43.231 |
| 87.52 | shadowsocks | 261.7 | 1.0 | 21.72 | 14.96 | 8.54 | 13.08 | 13.72 | Au1rxx-base64 | 38.121.43.225 |
| 87.48 | vless | 331.7 | 0.1 | 20.1 | 15.0 | 10.0 | 8.74 | 13.72 | Au1rxx-base64 | 185.95.231.156 |
| 87.03 | shadowsocks | 239.8 | 3.1 | 22.23 | 14.88 | 7.62 | 13.08 | 13.72 | Au1rxx-base64 | 193.151.163.18 |
| 86.93 | shadowsocks | 270.9 | 50.1 | 21.51 | 13.12 | 10.0 | 13.08 | 13.72 | Au1rxx-base64 | 38.22.17.129 |
| 86.75 | shadowsocks | 355.2 | 2.9 | 19.56 | 14.89 | 10.0 | 13.08 | 13.72 | Au1rxx-base64 | 167.88.63.99 |
| 86.65 | shadowsocks | 273.1 | 56.4 | 21.46 | 12.89 | 10.0 | 13.08 | 13.72 | Au1rxx-base64 | 185.215.132.18 |
| 86.35 | vless | 253.8 | 0.3 | 21.9 | 14.99 | 10.0 | 8.74 | 13.72 | Au1rxx-base64 | 47.253.226.114 |
| 86.06 | shadowsocks | 279.9 | 67.7 | 21.3 | 12.46 | 10.0 | 13.08 | 13.72 | Au1rxx-base64 | 149.40.57.134 |
| 85.96 | shadowsocks | 231.2 | 0.3 | 22.43 | 14.99 | 0.0 | 13.08 | 19.96 | Surfboard-tg-mixed | 45.86.51.18 |
| 85.77 | shadowsocks | 357.5 | 2.5 | 19.5 | 14.91 | 8.56 | 13.08 | 13.72 | Au1rxx-base64 | 134.195.198.163 |
| 85.69 | vless | 334.2 | 1.8 | 20.04 | 14.93 | 8.26 | 8.74 | 13.72 | Au1rxx-base64 | 38.91.101.135 |
| 85.55 | shadowsocks | 245.6 | 2.2 | 22.09 | 14.92 | 0.0 | 13.08 | 19.96 | Surfboard-tg-mixed | 138.197.89.234 |
| 85.19 | shadowsocks | 278.4 | 0.8 | 21.33 | 14.97 | 7.5 | 13.08 | 13.72 | Au1rxx-base64 | 67.220.73.247 |
| 85.15 | vless | 421.5 | 2.8 | 18.02 | 14.9 | 9.77 | 8.74 | 13.72 | Au1rxx-base64 | 149.40.57.135 |
| 84.99 | vless | 276.9 | 2.2 | 21.37 | 14.92 | 0.0 | 8.74 | 19.96 | Surfboard-tg-mixed | 38.125.120.177 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 0.95 | 0.886 | 44 | 14632 | prefer |
| Au1rxx-base64 | 0.898 | 0.832 | 196 | 1741 | prefer |
| zhangkai | 0.856 | 1.0 | 17 | 27 | prefer |
| Surfboard-tg-mixed | 0.732 | 0.654 | 185 | 8258 | prefer |
| ermaozi-get_subscribe | 0.324 | 1.0 | 2 | 326 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4899 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3999 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12859 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5317 | observe |
| barry-far-vless | 0.255 | None | 0 | 5538 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4470 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6752 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.245 | None | 0 | 1741 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 72 |
| speed | ClientOSError | - | 6 |
| cn-block | ClientOSError | - | 5 |
| 204 | TimeoutError | - | 5 |
| speed | TimeoutError | - | 5 |
| 204 | ProxyError | - | 4 |
| geo | ClientOSError | - | 2 |
| cn-block | ProxyError | - | 2 |
| 204 | ClientOSError | - | 1 |
| speed | ClientPayloadError | - | 1 |
| geo | ProxyError | - | 1 |
| cn-block | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 49 | 36 | - |
| global | False | 245 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
