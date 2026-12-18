# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-18 22:16:57 |
| 运行耗时 | 311.0s |
| 订阅源总数 | 87 |
| 健康订阅源 | 86 |
| 原始节点 | 80110 |
| 去重后节点 | 28842 |
| TCP 可达 | 3000 |
| 真实可用 | 1370 |
| Verified 输出 | 109 |
| Global 输出 | 300 |
| All 输出 | 28842 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 8.2 |
| geo | 1.6 |
| tcp | 58.7 |
| probe | 88.7 |
| real_test | 117.3 |
| china_check | 23.8 |
| write_verified | 0.1 |
| generate | 12.6 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 41465 |
| vmess | 21421 |
| shadowsocks | 11472 |
| trojan | 3990 |
| hysteria2 | 1302 |
| shadowsocksr | 173 |
| http | 171 |
| socks | 37 |
| anytls | 32 |
| tuic | 25 |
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
| 99.94 | vless | 234.4 | 0.4 | 22.35 | 14.99 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 5.161.16.83 |
| 99.88 | vless | 236.7 | 0.4 | 22.3 | 14.98 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 5.161.29.23 |
| 99.71 | vless | 243.6 | 0.8 | 22.14 | 14.97 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 185.230.230.16 |
| 98.97 | vless | 264.1 | 3.2 | 21.66 | 14.88 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 176.116.32.16 |
| 98.81 | vless | 275.8 | 4.9 | 21.39 | 14.82 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 40.27.216.34 |
| 98.65 | vless | 278.0 | 7.6 | 21.34 | 14.71 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 38.125.120.177 |
| 98.0 | vless | 261.3 | 1.6 | 21.73 | 14.94 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 40.27.216.52 |
| 97.77 | vless | 239.7 | 1.5 | 22.23 | 14.94 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 67.220.95.205 |
| 97.72 | vless | 243.7 | 0.5 | 22.14 | 14.98 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 216.106.176.28 |
| 97.62 | vless | 296.3 | 2.1 | 20.92 | 14.92 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 142.214.215.218 |
| 97.45 | vless | 252.3 | 2.3 | 21.94 | 14.91 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 173.232.186.43 |
| 97.15 | shadowsocks | 226.4 | 0.9 | 22.54 | 14.97 | 10.0 | 14.2 | 19.94 | Surfboard-tg-mixed | 172.111.38.72 |
| 97.14 | shadowsocks | 227.9 | 1.6 | 22.5 | 14.94 | 10.0 | 14.2 | 20.0 | Au1rxx-base64 | 172.111.38.69 |
| 97.0 | shadowsocks | 235.5 | 0.9 | 22.33 | 14.97 | 10.0 | 14.2 | 20.0 | Au1rxx-base64 | 176.116.33.18 |
| 96.77 | shadowsocks | 245.4 | 0.8 | 22.1 | 14.97 | 10.0 | 14.2 | 20.0 | Au1rxx-base64 | 38.91.100.187 |
| 96.66 | shadowsocks | 248.1 | 1.9 | 22.03 | 14.93 | 10.0 | 14.2 | 20.0 | Au1rxx-base64 | 176.116.32.18 |
| 96.57 | shadowsocks | 254.6 | 0.2 | 21.88 | 14.99 | 10.0 | 14.2 | 20.0 | Au1rxx-base64 | 38.128.66.47 |
| 96.53 | shadowsocks | 61.0 | 1.1 | 25.0 | 14.96 | 9.63 | 14.2 | 18.32 | mheidari-all | 38.91.107.19 |
| 96.52 | vless | 342.5 | 1.9 | 19.85 | 14.93 | 10.0 | 12.6 | 20.0 | Au1rxx-base64 | 64.50.179.16 |
| 96.51 | shadowsocks | 250.3 | 4.6 | 21.98 | 14.83 | 10.0 | 14.2 | 20.0 | Au1rxx-base64 | 38.114.121.171 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.975 | 529 | 1991 | prefer |
| mheidari-all | 1.0 | 0.933 | 463 | 15430 | prefer |
| Surfboard-tg-mixed | 0.999 | 0.921 | 456 | 8022 | prefer |
| xiaoji235-airport-v2ray-all | 0.391 | 1.0 | 2 | 6732 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4845 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1991 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3999 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 13267 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4863 | observe |
| barry-far-vless | 0.255 | None | 0 | 5070 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4571 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| barry-far-Sub2 | 0.195 | None | 0 | 498 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 57 |
| 204 | ProxyError | - | 8 |
| speed | TimeoutError | - | 5 |
| speed | ClientOSError | - | 3 |
| 204 | TimeoutError | - | 2 |
| speed | ClientPayloadError | - | 1 |
| geo | TimeoutError | - | 1 |
| speed | ProxyError | - | 1 |
| 204 | ClientOSError | - | 1 |
| geo | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 123 | 109 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
