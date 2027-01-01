# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2027-01-01 07:20:30 |
| 运行耗时 | 306.6s |
| 订阅源总数 | 86 |
| 健康订阅源 | 85 |
| 原始节点 | 75339 |
| 去重后节点 | 28304 |
| TCP 可达 | 3000 |
| 真实可用 | 1445 |
| Verified 输出 | 52 |
| Global 输出 | 300 |
| All 输出 | 28304 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.3 |
| geo | 1.5 |
| tcp | 63.8 |
| probe | 82.3 |
| real_test | 112.3 |
| china_check | 29.2 |
| write_verified | 0.0 |
| generate | 11.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 41697 |
| vmess | 15303 |
| shadowsocks | 12962 |
| trojan | 3197 |
| hysteria2 | 1296 |
| http | 567 |
| shadowsocksr | 190 |
| hysteria | 41 |
| socks | 38 |
| tuic | 28 |
| anytls | 20 |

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
| 72.31 | vless | 212.9 | 1.6 | 22.85 | 14.94 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 45.86.48.16 |
| 72.23 | vless | 211.4 | 4.6 | 22.88 | 14.83 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 95.215.201.7 |
| 70.33 | shadowsocks | 201.4 | 3.5 | 23.12 | 14.87 | 10.0 | 2.04 | 4.8 | mheidari-all | 45.86.48.18 |
| 69.14 | hysteria2 | 179.5 | 4.7 | 23.62 | 14.82 | 0.0 | 12.0 | 4.8 | mheidari-all | 198.104.121.78 |
| 69.09 | hysteria2 | 184.5 | 5.8 | 23.51 | 14.78 | 0.0 | 12.0 | 4.8 | mheidari-all | 161.114.115.174 |
| 68.82 | shadowsocks | 267.7 | 2.8 | 21.58 | 14.9 | 10.0 | 2.04 | 4.8 | mheidari-all | 37.120.147.10 |
| 68.76 | vless | 321.0 | 2.9 | 20.35 | 14.89 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 38.65.92.161 |
| 68.22 | vless | 130.2 | 2.0 | 24.76 | 14.93 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 151.245.168.2 |
| 68.1 | vless | 181.1 | 0.3 | 23.59 | 14.99 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 45.43.192.25 |
| 67.69 | vless | 194.6 | 2.7 | 23.27 | 14.9 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 45.43.192.43 |
| 67.66 | vless | 199.9 | 0.3 | 23.15 | 14.99 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 45.43.192.52 |
| 67.61 | shadowsocks | 261.1 | 1.7 | 21.73 | 14.94 | 10.0 | 2.04 | 4.8 | mheidari-all | 45.86.50.9 |
| 67.6 | vless | 196.5 | 4.0 | 23.23 | 14.85 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 45.43.192.88 |
| 67.54 | vless | 204.2 | 0.9 | 23.05 | 14.97 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 45.43.192.7 |
| 67.53 | vless | 204.9 | 0.9 | 23.04 | 14.97 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 50.3.39.16 |
| 67.51 | vless | 220.8 | 32.6 | 22.67 | 13.78 | 10.0 | 1.26 | 4.8 | mheidari-all | 45.43.206.97 |
| 67.42 | vless | 209.0 | 1.0 | 22.94 | 14.96 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 45.43.206.160 |
| 67.41 | vless | 206.1 | 3.2 | 23.01 | 14.88 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 45.43.192.34 |
| 67.37 | vless | 210.6 | 1.2 | 22.9 | 14.95 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 45.43.192.70 |
| 67.36 | vless | 213.0 | 0.2 | 22.85 | 14.99 | 10.0 | 1.26 | 3.26 | Au1rxx-base64 | 176.126.194.25 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.992 | 133 | 1995 | prefer |
| mheidari-all | 1.0 | 0.965 | 1221 | 18745 | prefer |
| zhangkai | 0.98 | 0.984 | 63 | 264 | prefer |
| Surfboard-tg-mixed | 0.966 | 0.905 | 42 | 6588 | prefer |
| Surfboard-tg-vless | 0.913 | 0.864 | 22 | 4077 | prefer |
| ermaozi-get_subscribe | 0.663 | 0.8 | 15 | 557 | observe |
| 10ium-ScrapeCategorize-Vless | 0.335 | 1.0 | 1 | 4935 | observe |
| SoliSpirit-all | 0.335 | 1.0 | 1 | 8607 | observe |
| peasoft-NoMoreWalls | 0.262 | 1.0 | 1 | 175 | observe |
| tg-LonUp_M | 0.26 | 1.0 | 1 | 118 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1995 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| barry-far-vless | 0.255 | None | 0 | 4110 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4445 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6732 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 45 |
| 204 | ProxyError | - | 5 |
| geo | ClientOSError | - | 2 |
| 204 | TimeoutError | - | 2 |
| 204 | ClientOSError | - | 1 |
| speed | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 59 | 52 | - |
| global | False | 277 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
