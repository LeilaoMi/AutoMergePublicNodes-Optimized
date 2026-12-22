# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-22 23:23:54 |
| 运行耗时 | 321.8s |
| 订阅源总数 | 89 |
| 健康订阅源 | 87 |
| 原始节点 | 82833 |
| 去重后节点 | 29739 |
| TCP 可达 | 3000 |
| 真实可用 | 1371 |
| Verified 输出 | 5 |
| Global 输出 | 300 |
| All 输出 | 29739 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.5 |
| geo | 1.5 |
| tcp | 62.5 |
| probe | 78.8 |
| real_test | 129.3 |
| china_check | 34.0 |
| write_verified | 0.1 |
| generate | 10.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 40800 |
| vmess | 23609 |
| shadowsocks | 12509 |
| trojan | 4022 |
| hysteria2 | 1354 |
| http | 198 |
| shadowsocksr | 175 |
| socks | 75 |
| anytls | 37 |
| hysteria | 28 |
| tuic | 26 |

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
| 101.66 | vless | 216.8 | 12.0 | 22.76 | 14.55 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 67.220.70.102 |
| 101.38 | vless | 186.1 | 2.0 | 23.47 | 14.92 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.192.79 |
| 101.33 | vless | 190.3 | 0.9 | 23.37 | 14.97 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 176.126.194.16 |
| 101.3 | vless | 190.9 | 1.1 | 23.36 | 14.96 | 8.63 | 14.35 | 20.0 | Au1rxx-base64 | 176.126.194.34 |
| 101.29 | vless | 191.1 | 1.3 | 23.35 | 14.95 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 176.126.192.16 |
| 101.26 | vless | 192.8 | 1.3 | 23.32 | 14.95 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 176.126.192.7 |
| 101.25 | vless | 192.9 | 1.4 | 23.31 | 14.95 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.192.16 |
| 101.17 | vless | 196.9 | 1.1 | 23.22 | 14.96 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.192.25 |
| 101.05 | vless | 196.1 | 5.0 | 23.24 | 14.81 | 8.65 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.192.34 |
| 101.02 | vless | 259.3 | 3.0 | 21.78 | 14.89 | 10.0 | 14.35 | 20.0 | Au1rxx-base64 | 38.145.220.193 |
| 100.98 | vless | 199.0 | 4.9 | 23.17 | 14.82 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.192.70 |
| 100.94 | vless | 207.9 | 1.2 | 22.97 | 14.96 | 8.66 | 14.35 | 20.0 | Au1rxx-base64 | 50.3.39.16 |
| 100.92 | vless | 207.1 | 1.2 | 22.98 | 14.95 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.97 |
| 100.91 | vless | 199.4 | 6.5 | 23.16 | 14.76 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 176.126.194.7 |
| 100.88 | vless | 208.5 | 1.7 | 22.95 | 14.94 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.106 |
| 100.86 | vless | 191.7 | 12.6 | 23.34 | 14.53 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 176.126.194.25 |
| 100.85 | vless | 209.9 | 1.7 | 22.92 | 14.94 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.43 |
| 100.85 | vless | 209.9 | 1.6 | 22.92 | 14.94 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.142 |
| 100.85 | vless | 210.0 | 1.5 | 22.92 | 14.94 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.25 |
| 100.84 | vless | 203.4 | 5.7 | 23.07 | 14.78 | 8.64 | 14.35 | 20.0 | Au1rxx-base64 | 45.43.206.34 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.971 | 550 | 1995 | prefer |
| Surfboard-tg-mixed | 1.0 | 0.931 | 346 | 7920 | prefer |
| mheidari-all | 1.0 | 0.941 | 523 | 16610 | prefer |
| Surfboard-tg-vless | 0.926 | 0.875 | 24 | 4564 | prefer |
| ermaozi-get_subscribe | 0.286 | 0.667 | 3 | 445 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4860 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1995 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3993 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 14162 | observe |
| barry-far-vless | 0.255 | None | 0 | 4809 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4632 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| xiaoji235-airport-v2ray-all | 0.207 | 0.0 | 1 | 6732 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 37 |
| speed | TimeoutError | - | 24 |
| 204 | TimeoutError | - | 5 |
| 204 | ProxyError | - | 3 |
| speed | ClientOSError | - | 3 |
| geo | ProxyError | - | 2 |
| 204 | ClientOSError | - | 1 |
| speed | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 80 | 5 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
