# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-15 14:15:14 |
| 运行耗时 | 326.3s |
| 订阅源总数 | 107 |
| 健康订阅源 | 87 |
| 原始节点 | 80128 |
| 去重后节点 | 28653 |
| TCP 可达 | 3000 |
| 真实可用 | 440 |
| Verified 输出 | 39 |
| Global 输出 | 300 |
| All 输出 | 28653 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 9.6 |
| geo | 1.5 |
| tcp | 85.3 |
| probe | 98.5 |
| real_test | 88.7 |
| china_check | 27.1 |
| write_verified | 0.0 |
| generate | 15.6 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 46622 |
| vmess | 17656 |
| shadowsocks | 9602 |
| trojan | 4248 |
| hysteria2 | 1555 |
| shadowsocksr | 152 |
| http | 115 |
| anytls | 61 |
| socks | 58 |
| tuic | 32 |
| hysteria | 27 |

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
| 93.52 | vless | 300.9 | 4.1 | 20.81 | 14.85 | 10.0 | 10.71 | 18.1 | Au1rxx-base64 | 38.125.120.177 |
| 91.88 | shadowsocks | 237.8 | 4.4 | 22.27 | 14.83 | 9.26 | 11.92 | 18.1 | Au1rxx-base64 | 45.86.51.18 |
| 91.76 | vless | 348.4 | 2.4 | 19.71 | 14.91 | 8.75 | 10.71 | 18.1 | Au1rxx-base64 | 38.91.101.196 |
| 91.46 | shadowsocks | 247.0 | 0.8 | 22.06 | 14.97 | 8.91 | 11.92 | 18.1 | Au1rxx-base64 | 185.230.230.18 |
| 91.22 | vless | 344.9 | 0.5 | 19.79 | 14.98 | 9.52 | 10.71 | 18.1 | Au1rxx-base64 | 38.128.66.32 |
| 91.09 | shadowsocks | 254.9 | 4.1 | 21.88 | 14.85 | 8.84 | 11.92 | 18.1 | Au1rxx-base64 | 193.151.163.18 |
| 91.03 | hysteria2 | 290.5 | 1.5 | 21.05 | 14.94 | 10.0 | 12.5 | 18.1 | Au1rxx-base64 | 172.87.24.53 |
| 90.15 | vless | 355.7 | 0.9 | 19.54 | 14.96 | 10.0 | 10.71 | 18.1 | Au1rxx-base64 | 74.208.55.79 |
| 90.0 | shadowsocks | 260.7 | 0.4 | 21.74 | 14.98 | 7.26 | 11.92 | 18.1 | Au1rxx-base64 | 108.181.133.138 |
| 89.82 | vless | 251.2 | 2.2 | 21.96 | 14.92 | 9.13 | 10.71 | 18.1 | Au1rxx-base64 | 5.161.29.23 |
| 89.41 | vless | 302.7 | 0.3 | 20.77 | 14.99 | 4.84 | 10.71 | 18.1 | Au1rxx-base64 | 66.70.179.198 |
| 88.91 | vless | 272.8 | 1.1 | 21.46 | 14.96 | 8.68 | 10.71 | 18.1 | Au1rxx-base64 | 5.161.16.83 |
| 88.75 | vless | 319.4 | 4.4 | 20.38 | 14.84 | 10.0 | 10.71 | 18.1 | Au1rxx-base64 | 38.145.220.193 |
| 88.02 | shadowsocks | 304.7 | 0.3 | 20.72 | 14.99 | 7.31 | 11.92 | 18.1 | Au1rxx-base64 | 169.197.140.247 |
| 88.02 | vless | 448.4 | 10.8 | 17.4 | 14.59 | 10.0 | 10.71 | 18.1 | Au1rxx-base64 | 149.40.57.135 |
| 87.72 | shadowsocks | 290.7 | 0.8 | 21.05 | 14.97 | 10.0 | 11.92 | 18.1 | Au1rxx-base64 | 38.91.107.57 |
| 86.66 | http | 317.9 | 0.5 | 20.42 | 14.98 | 0.0 | 14.32 | 19.44 | ermaozi | 172.64.68.89 |
| 86.45 | http | 319.6 | 5.0 | 20.38 | 14.81 | 0.0 | 14.32 | 19.44 | ermaozi | 172.64.69.89 |
| 86.22 | vless | 368.1 | 2.8 | 19.26 | 14.89 | 10.0 | 10.71 | 18.1 | Au1rxx-base64 | 185.95.231.156 |
| 85.4 | vless | 377.5 | 1.1 | 19.04 | 14.96 | 8.45 | 10.71 | 18.1 | Au1rxx-base64 | 172.235.50.209 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.964 | 0.9 | 259 | 1696 | prefer |
| ermaozi | 0.936 | 1.0 | 19 | 376 | prefer |
| mheidari-all | 0.846 | 0.778 | 45 | 15385 | prefer |
| Surfboard-tg-mixed | 0.769 | 0.691 | 223 | 8032 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6752 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4946 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 13085 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5225 | observe |
| barry-far-vless | 0.255 | None | 0 | 5534 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4500 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.243 | None | 0 | 1696 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 70 |
| 204 | ProxyError | - | 9 |
| 204 | TimeoutError | - | 7 |
| 204 | ClientOSError | - | 6 |
| speed | TimeoutError | - | 4 |
| cn-block | TimeoutError | - | 4 |
| cn-block | ClientOSError | - | 4 |
| speed | ClientOSError | - | 1 |
| speed | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 59 | 39 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
