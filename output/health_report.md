# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-04 21:04:26 |
| 运行耗时 | 309.4s |
| 订阅源总数 | 107 |
| 健康订阅源 | 86 |
| 原始节点 | 78295 |
| 去重后节点 | 27885 |
| TCP 可达 | 3000 |
| 真实可用 | 423 |
| Verified 输出 | 54 |
| Global 输出 | 300 |
| All 输出 | 27885 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.8 |
| geo | 1.5 |
| tcp | 80.5 |
| probe | 97.5 |
| real_test | 79.0 |
| china_check | 28.8 |
| write_verified | 0.0 |
| generate | 15.2 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45641 |
| vmess | 16783 |
| shadowsocks | 9466 |
| trojan | 4017 |
| hysteria2 | 2014 |
| shadowsocksr | 139 |
| http | 108 |
| socks | 48 |
| anytls | 35 |
| hysteria | 22 |
| tuic | 22 |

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
| 93.19 | shadowsocks | 262.3 | 2.2 | 21.71 | 14.92 | 9.94 | 11.9 | 18.72 | Au1rxx-base64 | 108.181.133.138 |
| 93.16 | shadowsocks | 241.1 | 4.2 | 22.2 | 14.84 | 10.0 | 11.9 | 18.72 | Au1rxx-base64 | 185.230.230.18 |
| 92.85 | vless | 359.7 | 4.9 | 19.45 | 14.82 | 10.0 | 9.86 | 18.72 | Au1rxx-base64 | 169.40.42.229 |
| 92.72 | shadowsocks | 256.6 | 6.4 | 21.84 | 14.76 | 10.0 | 11.9 | 18.72 | Au1rxx-base64 | 38.64.138.135 |
| 92.72 | vless | 368.6 | 2.5 | 19.24 | 14.9 | 10.0 | 9.86 | 18.72 | Au1rxx-base64 | 169.40.42.231 |
| 92.4 | shadowsocks | 240.1 | 0.6 | 22.22 | 14.98 | 9.08 | 11.9 | 18.72 | Au1rxx-base64 | 200.102.179.179 |
| 91.95 | shadowsocks | 291.1 | 1.0 | 21.04 | 14.96 | 10.0 | 11.9 | 18.72 | Au1rxx-base64 | 193.151.160.9 |
| 91.88 | shadowsocks | 293.5 | 4.3 | 20.98 | 14.84 | 10.0 | 11.9 | 18.72 | Au1rxx-base64 | 38.91.107.57 |
| 91.83 | vless | 404.5 | 4.3 | 18.41 | 14.84 | 10.0 | 9.86 | 18.72 | Au1rxx-base64 | 185.95.231.156 |
| 91.37 | shadowsocks | 256.5 | 17.7 | 21.84 | 14.34 | 9.07 | 11.9 | 18.72 | Au1rxx-base64 | 193.151.163.18 |
| 91.31 | vless | 352.1 | 2.0 | 19.63 | 14.92 | 10.0 | 9.86 | 18.72 | Au1rxx-base64 | 169.40.42.163 |
| 91.19 | shadowsocks | 269.7 | 10.2 | 21.53 | 14.62 | 10.0 | 11.9 | 18.72 | Au1rxx-base64 | 67.220.73.178 |
| 90.99 | shadowsocks | 293.3 | 3.2 | 20.99 | 14.88 | 10.0 | 11.9 | 18.72 | Au1rxx-base64 | 38.107.226.140 |
| 90.98 | shadowsocks | 323.6 | 5.3 | 20.29 | 14.8 | 9.77 | 11.9 | 18.72 | Au1rxx-base64 | 38.128.66.32 |
| 90.89 | vless | 366.5 | 4.2 | 19.29 | 14.84 | 10.0 | 9.86 | 18.72 | Au1rxx-base64 | 169.40.42.89 |
| 90.86 | vless | 315.3 | 4.8 | 20.48 | 14.82 | 10.0 | 9.86 | 18.72 | Au1rxx-base64 | 169.40.42.74 |
| 90.86 | vless | 365.9 | 4.2 | 19.31 | 14.84 | 10.0 | 9.86 | 18.72 | Au1rxx-base64 | 169.40.42.202 |
| 90.78 | shadowsocks | 343.9 | 4.2 | 19.82 | 14.84 | 10.0 | 11.9 | 18.72 | Au1rxx-base64 | 15.204.247.244 |
| 90.62 | vless | 355.4 | 0.2 | 19.55 | 14.99 | 10.0 | 9.86 | 18.72 | Au1rxx-base64 | 66.163.113.197 |
| 90.15 | vless | 394.5 | 2.1 | 18.65 | 14.92 | 10.0 | 9.86 | 18.72 | Au1rxx-base64 | 2.24.124.64 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.914 | 0.846 | 227 | 1785 | prefer |
| ermaozi | 0.904 | 1.0 | 18 | 389 | prefer |
| Surfboard-tg-mixed | 0.832 | 0.755 | 200 | 8051 | prefer |
| mheidari-all | 0.779 | 0.704 | 81 | 14595 | prefer |
| SoliSpirit-all | 0.335 | 1.0 | 1 | 11978 | observe |
| xiaoji235-airport-v2ray-all | 0.287 | 0.5 | 2 | 6752 | observe |
| tg-proxy_mtm | 0.266 | 1.0 | 1 | 283 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4685 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5477 | observe |
| barry-far-vless | 0.255 | None | 0 | 5685 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4437 | observe |
| ermaozi-get_subscribe | 0.253 | 0.5 | 4 | 326 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.246 | None | 0 | 1785 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 75 |
| 204 | ProxyError | - | 9 |
| speed | TimeoutError | - | 7 |
| cn-block | ClientOSError | - | 7 |
| 204 | TimeoutError | - | 5 |
| cn-block | TimeoutError | - | 4 |
| speed | ClientOSError | - | 3 |
| geo | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 41 | 54 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
