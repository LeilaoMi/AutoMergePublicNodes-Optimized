# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-05 08:06:37 |
| 运行耗时 | 287.1s |
| 订阅源总数 | 107 |
| 健康订阅源 | 86 |
| 原始节点 | 78255 |
| 去重后节点 | 28044 |
| TCP 可达 | 3000 |
| 真实可用 | 423 |
| Verified 输出 | 108 |
| Global 输出 | 300 |
| All 输出 | 28044 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.4 |
| geo | 1.7 |
| tcp | 79.7 |
| probe | 92.0 |
| real_test | 71.5 |
| china_check | 22.1 |
| write_verified | 0.1 |
| generate | 14.6 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45058 |
| vmess | 17071 |
| shadowsocks | 9698 |
| trojan | 4051 |
| hysteria2 | 1876 |
| http | 175 |
| shadowsocksr | 147 |
| socks | 79 |
| anytls | 44 |
| hysteria | 32 |
| tuic | 24 |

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
| 97.0 | vless | 250.2 | 1.2 | 21.99 | 14.96 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 159.89.87.21 |
| 95.31 | vless | 280.2 | 0.8 | 21.29 | 14.97 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 38.128.66.32 |
| 94.42 | vless | 362.9 | 0.3 | 19.38 | 14.99 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 169.40.42.231 |
| 93.42 | vless | 288.9 | 0.2 | 21.09 | 14.99 | 9.79 | 11.77 | 18.28 | Au1rxx-base64 | 66.163.113.197 |
| 93.41 | vless | 406.3 | 0.2 | 18.37 | 14.99 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 185.95.231.156 |
| 92.66 | vless | 369.9 | 2.4 | 19.22 | 14.91 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 169.40.42.89 |
| 92.58 | vless | 289.4 | 5.7 | 21.08 | 14.78 | 7.67 | 11.77 | 18.28 | Au1rxx-base64 | 2.24.124.64 |
| 92.52 | vless | 347.8 | 4.0 | 19.73 | 14.85 | 9.89 | 11.77 | 18.28 | Au1rxx-base64 | 38.91.101.196 |
| 92.27 | shadowsocks | 261.3 | 0.3 | 21.73 | 14.99 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 38.128.66.32 |
| 92.23 | vless | 383.7 | 2.5 | 18.9 | 14.91 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 169.40.42.74 |
| 92.07 | shadowsocks | 256.9 | 8.4 | 21.83 | 14.69 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 38.91.100.39 |
| 92.01 | shadowsocks | 259.8 | 7.9 | 21.76 | 14.7 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 193.151.163.18 |
| 91.83 | shadowsocks | 270.8 | 6.2 | 21.51 | 14.77 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 200.102.179.179 |
| 91.62 | shadowsocks | 288.2 | 1.1 | 21.11 | 14.96 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 193.151.160.9 |
| 91.6 | vless | 332.9 | 0.2 | 20.07 | 14.99 | 6.49 | 11.77 | 18.28 | Au1rxx-base64 | 38.91.101.135 |
| 91.31 | shadowsocks | 289.8 | 3.2 | 21.07 | 14.88 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 193.151.160.18 |
| 91.28 | shadowsocks | 272.7 | 33.1 | 21.47 | 13.76 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 108.181.133.138 |
| 91.25 | shadowsocks | 297.6 | 5.1 | 20.89 | 14.81 | 10.0 | 11.77 | 18.28 | Au1rxx-base64 | 38.91.107.57 |
| 90.51 | shadowsocks | 266.2 | 1.6 | 21.62 | 14.94 | 8.4 | 11.77 | 18.28 | Au1rxx-base64 | 149.40.57.135 |
| 90.37 | vless | 329.9 | 1.3 | 20.14 | 14.95 | 7.5 | 11.77 | 18.28 | Au1rxx-base64 | 38.91.106.247 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.997 | 1.0 | 47 | 428 | prefer |
| Au1rxx-base64 | 0.956 | 0.889 | 262 | 1731 | prefer |
| mheidari-all | 0.772 | 0.708 | 24 | 14776 | prefer |
| Surfboard-tg-mixed | 0.735 | 0.656 | 192 | 8216 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6752 | observe |
| tg-proxy_mtm | 0.267 | 1.0 | 1 | 302 | observe |
| ripaojiedian-freenode | 0.256 | 1.0 | 1 | 23 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4685 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 11912 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5315 | observe |
| barry-far-vless | 0.255 | None | 0 | 5528 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4437 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.244 | None | 0 | 1731 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 72 |
| 204 | TimeoutError | - | 7 |
| 204 | ProxyError | - | 6 |
| speed | ClientOSError | - | 6 |
| speed | TimeoutError | - | 5 |
| 204 | ClientOSError | - | 3 |
| cn-block | ClientOSError | - | 2 |
| geo | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 54 | 108 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
