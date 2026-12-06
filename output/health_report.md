# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-06 20:47:39 |
| 运行耗时 | 304.6s |
| 订阅源总数 | 107 |
| 健康订阅源 | 85 |
| 原始节点 | 79348 |
| 去重后节点 | 28231 |
| TCP 可达 | 3000 |
| 真实可用 | 327 |
| Verified 输出 | 68 |
| Global 输出 | 300 |
| All 输出 | 28231 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.0 |
| geo | 1.5 |
| tcp | 80.2 |
| probe | 83.5 |
| real_test | 81.5 |
| china_check | 41.0 |
| write_verified | 0.0 |
| generate | 12.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45782 |
| vmess | 16873 |
| shadowsocks | 9766 |
| trojan | 4516 |
| hysteria2 | 1955 |
| shadowsocksr | 146 |
| http | 144 |
| socks | 69 |
| anytls | 42 |
| hysteria | 33 |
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
| 93.02 | shadowsocks | 247.9 | 6.5 | 22.04 | 14.76 | 10.0 | 11.98 | 18.74 | Au1rxx-base64 | 185.230.230.18 |
| 92.91 | vless | 299.0 | 6.0 | 20.86 | 14.78 | 8.55 | 9.98 | 18.74 | Au1rxx-base64 | 2.24.124.64 |
| 92.46 | shadowsocks | 247.4 | 5.0 | 22.05 | 14.81 | 9.38 | 11.98 | 18.74 | Au1rxx-base64 | 172.111.38.72 |
| 91.57 | shadowsocks | 241.6 | 4.2 | 22.19 | 14.84 | 8.32 | 11.98 | 18.74 | Au1rxx-base64 | 45.86.51.18 |
| 91.14 | shadowsocks | 337.9 | 1.1 | 19.96 | 14.96 | 10.0 | 11.98 | 18.74 | Au1rxx-base64 | 149.40.57.138 |
| 91.11 | shadowsocks | 288.4 | 2.5 | 21.1 | 14.91 | 10.0 | 11.98 | 18.74 | Au1rxx-base64 | 38.91.107.57 |
| 90.97 | shadowsocks | 256.7 | 1.9 | 21.84 | 14.93 | 7.98 | 11.98 | 18.74 | Au1rxx-base64 | 193.151.163.18 |
| 90.72 | shadowsocks | 293.5 | 7.0 | 20.98 | 14.74 | 9.14 | 11.98 | 18.74 | Au1rxx-base64 | 193.151.160.18 |
| 90.46 | vless | 335.6 | 1.8 | 20.01 | 14.93 | 9.61 | 9.98 | 18.74 | Au1rxx-base64 | 169.40.42.74 |
| 90.39 | shadowsocks | 257.8 | 0.6 | 21.81 | 14.98 | 8.41 | 11.98 | 18.74 | Au1rxx-base64 | 67.220.73.178 |
| 90.04 | shadowsocks | 358.3 | 3.6 | 19.48 | 14.87 | 10.0 | 11.98 | 18.74 | Au1rxx-base64 | 38.91.107.188 |
| 89.76 | shadowsocks | 299.2 | 1.8 | 20.85 | 14.93 | 7.76 | 11.98 | 18.74 | Au1rxx-base64 | 38.107.226.140 |
| 89.76 | shadowsocks | 363.1 | 1.7 | 19.37 | 14.93 | 10.0 | 11.98 | 18.74 | Au1rxx-base64 | 67.220.73.247 |
| 88.87 | shadowsocks | 363.1 | 3.9 | 19.37 | 14.85 | 8.43 | 11.98 | 18.74 | Au1rxx-base64 | 149.40.57.133 |
| 88.86 | shadowsocks | 306.9 | 0.7 | 20.67 | 14.97 | 10.0 | 11.98 | 18.74 | Au1rxx-base64 | 38.64.138.135 |
| 88.48 | shadowsocks | 387.5 | 5.2 | 18.81 | 14.8 | 10.0 | 11.98 | 18.74 | Au1rxx-base64 | 162.251.62.31 |
| 88.38 | shadowsocks | 362.8 | 1.8 | 19.38 | 14.93 | 10.0 | 11.98 | 18.74 | Au1rxx-base64 | 134.195.198.163 |
| 88.23 | vless | 378.5 | 0.2 | 19.02 | 14.99 | 8.24 | 9.98 | 18.74 | Au1rxx-base64 | 38.91.106.247 |
| 88.09 | vless | 284.0 | 1.2 | 21.2 | 14.96 | 8.47 | 9.98 | 18.74 | Au1rxx-base64 | 154.40.137.87 |
| 87.89 | vless | 293.5 | 1.1 | 20.98 | 14.96 | 8.43 | 9.98 | 18.74 | Au1rxx-base64 | 149.40.57.135 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.981 | 1.0 | 25 | 441 | prefer |
| Au1rxx-base64 | 0.806 | 0.736 | 284 | 1783 | prefer |
| mheidari-all | 0.646 | 0.567 | 150 | 14917 | observe |
| Surfboard-tg-mixed | 0.519 | 1.0 | 5 | 8516 | observe |
| ermaozi-get_subscribe | 0.284 | 0.667 | 3 | 379 | observe |
| tg-oneclickvpnkeys | 0.258 | 1.0 | 1 | 74 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4731 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3997 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12272 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5418 | observe |
| barry-far-vless | 0.255 | None | 0 | 5546 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6752 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.246 | None | 0 | 1783 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 117 |
| 204 | ProxyError | - | 6 |
| cn-block | ClientOSError | - | 5 |
| speed | ClientOSError | - | 5 |
| geo | TimeoutError | - | 3 |
| 204 | TimeoutError | - | 2 |
| speed | status | 403 | 1 |
| cn-block | TimeoutError | - | 1 |
| geo | ClientOSError | - | 1 |
| cn-block | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 113 | 68 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
