# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-11 15:28:33 |
| 运行耗时 | 298.6s |
| 订阅源总数 | 107 |
| 健康订阅源 | 87 |
| 原始节点 | 76536 |
| 去重后节点 | 28660 |
| TCP 可达 | 3000 |
| 真实可用 | 242 |
| Verified 输出 | 49 |
| Global 输出 | 245 |
| All 输出 | 28660 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.6 |
| geo | 1.6 |
| tcp | 85.2 |
| probe | 97.0 |
| real_test | 68.9 |
| china_check | 25.1 |
| write_verified | 0.0 |
| generate | 15.3 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45096 |
| vmess | 16184 |
| shadowsocks | 9544 |
| trojan | 3983 |
| hysteria2 | 1316 |
| shadowsocksr | 153 |
| http | 93 |
| socks | 80 |
| anytls | 45 |
| hysteria | 25 |
| tuic | 17 |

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
| 98.63 | vless | 262.8 | 1.8 | 21.69 | 14.93 | 10.0 | 12.69 | 19.32 | Au1rxx-base64 | 38.125.120.177 |
| 94.6 | vless | 310.5 | 52.9 | 20.59 | 13.02 | 9.37 | 12.69 | 19.32 | Au1rxx-base64 | 67.220.73.204 |
| 93.95 | vless | 320.9 | 3.7 | 20.35 | 14.86 | 10.0 | 12.69 | 19.32 | Au1rxx-base64 | 154.40.137.87 |
| 93.25 | vless | 322.5 | 2.5 | 20.31 | 14.91 | 10.0 | 12.69 | 19.32 | Au1rxx-base64 | 66.70.179.198 |
| 92.86 | shadowsocks | 320.0 | 1.7 | 20.37 | 14.94 | 10.0 | 13.01 | 19.32 | Au1rxx-base64 | 193.151.160.9 |
| 91.31 | hysteria2 | 374.3 | 43.4 | 19.11 | 13.37 | 10.0 | 13.75 | 19.32 | Au1rxx-base64 | 172.87.24.53 |
| 90.64 | vless | 354.7 | 1.1 | 19.57 | 14.96 | 10.0 | 12.69 | 19.32 | Au1rxx-base64 | 38.128.66.32 |
| 89.64 | hysteria2 | 412.8 | 4.8 | 18.22 | 14.82 | 9.93 | 13.75 | 19.32 | Au1rxx-base64 | 45.139.196.56 |
| 88.89 | vless | 432.1 | 2.2 | 17.78 | 14.92 | 10.0 | 12.69 | 19.32 | Au1rxx-base64 | 172.235.50.209 |
| 88.29 | shadowsocks | 273.6 | 3.8 | 21.44 | 14.86 | 10.0 | 13.01 | 19.32 | Au1rxx-base64 | 185.230.230.18 |
| 85.53 | shadowsocks | 254.2 | 0.3 | 21.89 | 14.99 | 0.0 | 13.01 | 19.64 | mheidari-all | 108.181.133.138 |
| 84.97 | shadowsocks | 253.6 | 2.3 | 21.91 | 14.91 | 0.0 | 13.01 | 19.64 | mheidari-all | 38.91.100.39 |
| 84.54 | vless | 552.5 | 4.1 | 14.99 | 14.85 | 9.83 | 12.69 | 19.32 | Au1rxx-base64 | 57.131.38.163 |
| 84.37 | hysteria2 | 289.1 | 0.7 | 21.08 | 14.98 | 0.0 | 13.75 | 19.64 | mheidari-all | 64.83.0.161 |
| 84.23 | shadowsocks | 288.7 | 0.2 | 21.09 | 14.99 | 0.0 | 13.01 | 19.64 | mheidari-all | 193.151.160.18 |
| 84.08 | vless | 632.3 | 2.6 | 13.14 | 14.9 | 10.0 | 12.69 | 19.32 | Au1rxx-base64 | 38.91.101.196 |
| 83.96 | shadowsocks | 298.8 | 1.4 | 20.86 | 14.95 | 0.0 | 13.01 | 19.64 | mheidari-all | 38.91.107.57 |
| 83.58 | shadowsocks | 306.0 | 1.0 | 20.69 | 14.96 | 0.0 | 13.01 | 19.64 | mheidari-all | 169.197.140.247 |
| 83.04 | vless | 588.2 | 0.3 | 14.16 | 14.99 | 9.75 | 12.69 | 19.32 | Au1rxx-base64 | 82.39.171.12 |
| 82.9 | vless | 420.4 | 2.7 | 18.05 | 14.9 | 8.98 | 12.69 | 19.32 | Au1rxx-base64 | 45.95.169.44 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.998 | 0.936 | 47 | 8288 | prefer |
| zhangkai | 0.856 | 1.0 | 17 | 27 | prefer |
| mheidari-all | 0.755 | 0.677 | 201 | 15121 | prefer |
| Au1rxx-base64 | 0.686 | 0.683 | 60 | 224 | observe |
| ermaozi-get_subscribe | 0.371 | 1.0 | 3 | 326 | observe |
| SoliSpirit-all | 0.335 | 1.0 | 1 | 12759 | observe |
| ermaozi | 0.313 | 1.0 | 2 | 54 | observe |
| tg-LonUp_M | 0.275 | 0.667 | 3 | 163 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4901 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5358 | observe |
| barry-far-vless | 0.255 | None | 0 | 5580 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4486 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6752 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 54 |
| cn-block | ClientOSError | - | 7 |
| 204 | ClientOSError | - | 7 |
| 204 | TimeoutError | - | 7 |
| 204 | ProxyError | - | 5 |
| cn-block | ProxyError | - | 2 |
| speed | TimeoutError | - | 2 |
| speed | ClientOSError | - | 2 |
| cn-block | TimeoutError | - | 1 |
| geo | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 30 | 49 | - |
| global | False | 300 | 245 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
