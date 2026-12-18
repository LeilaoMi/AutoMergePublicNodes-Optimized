# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-18 11:54:55 |
| 运行耗时 | 302.0s |
| 订阅源总数 | 87 |
| 健康订阅源 | 86 |
| 原始节点 | 80175 |
| 去重后节点 | 29089 |
| TCP 可达 | 3000 |
| 真实可用 | 1306 |
| Verified 输出 | 71 |
| Global 输出 | 300 |
| All 输出 | 29089 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 7.6 |
| geo | 1.5 |
| tcp | 60.3 |
| probe | 79.7 |
| real_test | 115.8 |
| china_check | 26.9 |
| write_verified | 0.0 |
| generate | 10.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42199 |
| vmess | 20797 |
| shadowsocks | 11467 |
| trojan | 4002 |
| hysteria2 | 1283 |
| shadowsocksr | 181 |
| http | 125 |
| socks | 41 |
| anytls | 32 |
| tuic | 26 |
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
| 99.77 | vless | 264.1 | 0.6 | 21.67 | 14.98 | 10.0 | 13.12 | 20.0 | Au1rxx-base64 | 185.215.133.16 |
| 98.99 | vless | 297.8 | 0.3 | 20.88 | 14.99 | 10.0 | 13.12 | 20.0 | Au1rxx-base64 | 5.161.16.83 |
| 98.91 | vless | 287.8 | 8.7 | 21.12 | 14.67 | 10.0 | 13.12 | 20.0 | Au1rxx-base64 | 142.214.215.218 |
| 97.46 | vless | 320.5 | 0.5 | 20.36 | 14.98 | 10.0 | 13.12 | 20.0 | Au1rxx-base64 | 38.128.66.32 |
| 97.44 | vless | 296.8 | 0.8 | 20.91 | 14.97 | 10.0 | 13.12 | 20.0 | Au1rxx-base64 | 5.161.29.23 |
| 97.32 | vless | 283.1 | 0.7 | 21.23 | 14.97 | 10.0 | 13.12 | 20.0 | Au1rxx-base64 | 173.232.182.160 |
| 97.05 | shadowsocks | 237.1 | 0.8 | 22.29 | 14.97 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 173.232.182.9 |
| 96.98 | shadowsocks | 240.3 | 0.9 | 22.22 | 14.97 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 76.9.109.9 |
| 96.94 | shadowsocks | 239.2 | 2.5 | 22.24 | 14.91 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 38.68.135.46 |
| 96.93 | shadowsocks | 242.4 | 0.9 | 22.17 | 14.97 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 167.88.62.67 |
| 96.89 | shadowsocks | 241.8 | 2.2 | 22.18 | 14.92 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 216.106.178.242 |
| 96.89 | shadowsocks | 245.3 | 0.1 | 22.1 | 15.0 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 216.152.155.210 |
| 96.88 | shadowsocks | 243.9 | 1.2 | 22.13 | 14.96 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 167.88.62.42 |
| 96.87 | shadowsocks | 243.5 | 1.6 | 22.14 | 14.94 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 76.9.109.18 |
| 96.83 | shadowsocks | 245.2 | 1.7 | 22.1 | 14.94 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 173.232.182.90 |
| 96.82 | shadowsocks | 247.5 | 0.6 | 22.05 | 14.98 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 38.68.135.212 |
| 96.81 | shadowsocks | 248.4 | 0.3 | 22.03 | 14.99 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 38.68.135.243 |
| 96.81 | shadowsocks | 248.5 | 0.1 | 22.02 | 15.0 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 76.9.109.54 |
| 96.74 | shadowsocks | 248.7 | 1.8 | 22.02 | 14.93 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 216.106.178.79 |
| 96.7 | shadowsocks | 249.5 | 2.5 | 22.0 | 14.91 | 10.0 | 14.29 | 20.0 | Au1rxx-base64 | 23.150.248.187 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.97 | 644 | 1984 | prefer |
| mheidari-all | 1.0 | 0.928 | 404 | 15837 | prefer |
| Surfboard-tg-mixed | 0.944 | 0.866 | 350 | 8027 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| chromego_merge | 0.273 | 1.0 | 1 | 454 | observe |
| tg-Farah_VPN | 0.263 | 1.0 | 1 | 198 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4845 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3991 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12832 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4894 | observe |
| barry-far-vless | 0.255 | None | 0 | 5187 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4526 | observe |
| Au1rxx-clash | 0.254 | None | 0 | 1984 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 75 |
| speed | TimeoutError | - | 9 |
| 204 | TimeoutError | - | 4 |
| 204 | ProxyError | - | 2 |
| speed | ClientOSError | - | 2 |
| 204 | ClientOSError | - | 1 |
| speed | ClientPayloadError | - | 1 |
| geo | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 60 | 71 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
