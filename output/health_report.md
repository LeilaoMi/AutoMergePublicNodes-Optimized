# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-26 22:08:28 |
| 运行耗时 | 297.9s |
| 订阅源总数 | 89 |
| 健康订阅源 | 86 |
| 原始节点 | 75725 |
| 去重后节点 | 26134 |
| TCP 可达 | 3000 |
| 真实可用 | 1447 |
| Verified 输出 | 3 |
| Global 输出 | 300 |
| All 输出 | 26134 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 4.6 |
| geo | 1.4 |
| tcp | 58.8 |
| probe | 73.0 |
| real_test | 130.0 |
| china_check | 21.3 |
| write_verified | 0.0 |
| generate | 8.8 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 41152 |
| vmess | 15337 |
| shadowsocks | 13488 |
| trojan | 3352 |
| hysteria2 | 1313 |
| http | 732 |
| shadowsocksr | 187 |
| socks | 81 |
| anytls | 35 |
| hysteria | 25 |
| tuic | 23 |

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
| 102.42 | vless | 203.9 | 1.3 | 23.06 | 14.95 | 10.0 | 14.41 | 20.0 | mheidari-all | 38.114.121.13 |
| 102.28 | vless | 211.2 | 0.6 | 22.89 | 14.98 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 38.64.138.149 |
| 102.25 | vless | 210.8 | 1.7 | 22.9 | 14.94 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 38.64.138.241 |
| 102.22 | vless | 203.5 | 6.9 | 23.07 | 14.74 | 10.0 | 14.41 | 20.0 | mheidari-all | 38.128.66.160 |
| 102.21 | vless | 209.1 | 3.6 | 22.94 | 14.86 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 162.251.61.199 |
| 102.18 | vless | 214.8 | 0.7 | 22.8 | 14.97 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 38.64.138.2 |
| 102.15 | vless | 215.2 | 1.6 | 22.8 | 14.94 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 38.64.138.51 |
| 102.09 | vless | 214.1 | 3.6 | 22.82 | 14.86 | 10.0 | 14.41 | 20.0 | mheidari-all | 38.64.138.103 |
| 102.05 | vless | 219.9 | 1.2 | 22.69 | 14.95 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 38.64.138.108 |
| 101.88 | vless | 221.9 | 4.5 | 22.64 | 14.83 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 38.128.66.93 |
| 101.63 | vless | 237.6 | 1.7 | 22.28 | 14.94 | 10.0 | 14.41 | 20.0 | mheidari-all | 38.64.138.146 |
| 101.57 | vless | 238.9 | 2.5 | 22.25 | 14.91 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 154.40.137.87 |
| 101.55 | vless | 240.0 | 2.1 | 22.22 | 14.92 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 142.214.215.218 |
| 101.52 | vless | 221.9 | 14.1 | 22.64 | 14.47 | 10.0 | 14.41 | 20.0 | mheidari-all | 38.64.138.138 |
| 101.23 | vless | 252.2 | 3.1 | 21.94 | 14.88 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 178.93.212.115 |
| 101.17 | vless | 252.7 | 4.4 | 21.93 | 14.83 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 178.93.212.133 |
| 101.12 | vless | 259.6 | 1.5 | 21.77 | 14.94 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 178.93.212.178 |
| 101.09 | vless | 258.9 | 2.9 | 21.79 | 14.89 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 178.93.212.160 |
| 101.06 | vless | 263.5 | 0.9 | 21.68 | 14.97 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 173.232.182.25 |
| 101.03 | vless | 261.1 | 3.0 | 21.73 | 14.89 | 10.0 | 14.41 | 20.0 | Au1rxx-base64 | 178.93.212.61 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.952 | 332 | 1994 | prefer |
| Surfboard-tg-mixed | 1.0 | 0.984 | 122 | 7499 | prefer |
| mheidari-all | 1.0 | 0.926 | 1088 | 16508 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| ninja-vless | 0.325 | 1.0 | 1 | 1757 | observe |
| ermaozi | 0.28 | 1.0 | 1 | 619 | observe |
| tg-V2SayFree | 0.256 | 1.0 | 1 | 26 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4819 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1994 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 8837 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4396 | observe |
| barry-far-vless | 0.255 | None | 0 | 4640 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4288 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 48 |
| 204 | TimeoutError | - | 27 |
| speed | ClientOSError | - | 7 |
| 204 | ProxyError | - | 6 |
| geo | TimeoutError | - | 4 |
| 204 | ClientOSError | - | 3 |
| speed | TimeoutError | - | 2 |
| speed | ProxyError | - | 1 |
| geo | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 4 | 3 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
