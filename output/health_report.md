# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-18 05:42:32 |
| 运行耗时 | 273.8s |
| 订阅源总数 | 87 |
| 健康订阅源 | 85 |
| 原始节点 | 79435 |
| 去重后节点 | 28530 |
| TCP 可达 | 3000 |
| 真实可用 | 921 |
| Verified 输出 | 60 |
| Global 输出 | 300 |
| All 输出 | 28530 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.4 |
| geo | 1.4 |
| tcp | 56.2 |
| probe | 71.0 |
| real_test | 95.2 |
| china_check | 35.5 |
| write_verified | 0.0 |
| generate | 9.0 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 41582 |
| vmess | 20941 |
| shadowsocks | 11166 |
| trojan | 4029 |
| hysteria2 | 1296 |
| shadowsocksr | 171 |
| http | 125 |
| socks | 44 |
| anytls | 32 |
| tuic | 27 |
| hysteria | 22 |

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
| 101.1 | vless | 222.2 | 0.6 | 22.63 | 14.98 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 176.116.34.7 |
| 100.4 | vless | 253.5 | 0.1 | 21.91 | 15.0 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 185.215.133.16 |
| 99.02 | vless | 218.2 | 1.7 | 22.73 | 14.94 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 185.204.92.16 |
| 97.77 | vless | 280.5 | 3.9 | 21.29 | 14.85 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 38.145.220.193 |
| 97.53 | vless | 250.0 | 1.2 | 21.99 | 14.96 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 45.43.192.16 |
| 97.49 | vless | 316.6 | 1.1 | 20.45 | 14.96 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 38.76.150.25 |
| 97.3 | vless | 347.0 | 4.4 | 19.75 | 14.83 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 23.238.110.6 |
| 97.11 | shadowsocks | 204.8 | 1.0 | 23.04 | 14.96 | 10.0 | 13.61 | 20.0 | Au1rxx-base64 | 176.116.34.18 |
| 97.08 | shadowsocks | 204.7 | 1.9 | 23.04 | 14.93 | 10.0 | 13.61 | 20.0 | Au1rxx-base64 | 176.116.34.9 |
| 97.08 | vless | 239.5 | 1.1 | 22.23 | 14.96 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 176.126.194.25 |
| 96.45 | vless | 256.3 | 13.2 | 21.85 | 14.51 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 176.126.194.16 |
| 96.36 | shadowsocks | 185.2 | 33.2 | 23.49 | 13.76 | 10.0 | 13.61 | 20.0 | Au1rxx-base64 | 45.86.50.9 |
| 96.25 | shadowsocks | 241.6 | 1.4 | 22.19 | 14.95 | 10.0 | 13.61 | 20.0 | Au1rxx-base64 | 66.163.114.236 |
| 96.23 | vless | 244.9 | 1.9 | 22.11 | 14.93 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 176.126.194.34 |
| 96.05 | shadowsocks | 225.9 | 0.8 | 22.55 | 14.97 | 10.0 | 13.61 | 20.0 | Au1rxx-base64 | 176.126.192.18 |
| 96.0 | shadowsocks | 230.2 | 0.5 | 22.45 | 14.98 | 10.0 | 13.61 | 20.0 | Au1rxx-base64 | 176.126.194.27 |
| 95.64 | shadowsocks | 259.6 | 6.4 | 21.77 | 14.76 | 10.0 | 13.61 | 20.0 | Au1rxx-base64 | 139.64.164.78 |
| 95.58 | shadowsocks | 227.5 | 6.3 | 22.51 | 14.76 | 10.0 | 13.61 | 20.0 | Au1rxx-base64 | 158.173.4.209 |
| 95.36 | shadowsocks | 229.1 | 6.2 | 22.48 | 14.77 | 10.0 | 13.61 | 20.0 | Au1rxx-base64 | 45.43.206.162 |
| 95.09 | vless | 237.6 | 0.7 | 22.28 | 14.98 | 10.0 | 13.49 | 20.0 | Au1rxx-base64 | 79.110.53.18 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.963 | 545 | 1955 | prefer |
| Surfboard-tg-mixed | 1.0 | 0.968 | 31 | 8141 | prefer |
| mheidari-all | 0.973 | 0.895 | 392 | 15275 | prefer |
| tg-Farah_VPN | 0.514 | 0.8 | 10 | 197 | observe |
| ermaozi | 0.458 | 1.0 | 5 | 464 | observe |
| SoliSpirit-all | 0.335 | 1.0 | 1 | 12670 | observe |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4675 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3996 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4977 | observe |
| barry-far-vless | 0.255 | None | 0 | 5181 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4526 | observe |
| Au1rxx-clash | 0.253 | None | 0 | 1955 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 40 |
| speed | TimeoutError | - | 8 |
| geo | ClientOSError | - | 6 |
| cn-block | ClientOSError | - | 3 |
| cn-block | ProxyError | - | 2 |
| cn-block | TimeoutError | - | 2 |
| 204 | ClientOSError | - | 1 |
| 204 | TimeoutError | - | 1 |
| speed | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 91 | 60 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
