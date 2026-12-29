# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-29 20:15:35 |
| 运行耗时 | 330.0s |
| 订阅源总数 | 86 |
| 健康订阅源 | 85 |
| 原始节点 | 77818 |
| 去重后节点 | 26792 |
| TCP 可达 | 3000 |
| 真实可用 | 744 |
| Verified 输出 | 11 |
| Global 输出 | 300 |
| All 输出 | 26792 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 8.5 |
| geo | 1.5 |
| tcp | 54.6 |
| probe | 102.4 |
| real_test | 122.4 |
| china_check | 25.6 |
| write_verified | 0.0 |
| generate | 15.0 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 43351 |
| vmess | 15491 |
| shadowsocks | 13612 |
| trojan | 3116 |
| hysteria2 | 1391 |
| http | 565 |
| shadowsocksr | 152 |
| socks | 62 |
| hysteria | 30 |
| anytls | 27 |
| tuic | 21 |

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
| 92.21 | vless | 249.0 | 6.6 | 22.01 | 14.75 | 10.0 | 10.25 | 15.2 | mheidari-all | 45.86.51.16 |
| 92.03 | vless | 244.9 | 3.5 | 22.11 | 14.87 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 185.155.103.7 |
| 91.9 | vless | 253.7 | 1.5 | 21.91 | 14.94 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 176.116.33.16 |
| 90.8 | vless | 255.7 | 3.0 | 21.86 | 14.89 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 5.161.16.83 |
| 90.11 | vless | 285.8 | 0.6 | 21.16 | 14.98 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 142.214.215.218 |
| 90.07 | vless | 246.5 | 1.3 | 22.07 | 14.95 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 5.161.29.23 |
| 90.07 | vless | 331.7 | 2.0 | 20.1 | 14.92 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 151.245.168.2 |
| 89.99 | vless | 263.0 | 3.9 | 21.69 | 14.85 | 10.0 | 10.25 | 15.2 | mheidari-all | 38.64.138.149 |
| 89.24 | vless | 255.9 | 1.5 | 21.85 | 14.94 | 10.0 | 10.25 | 15.2 | mheidari-all | 67.220.95.182 |
| 89.17 | vless | 265.0 | 13.9 | 21.64 | 14.48 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 67.220.95.197 |
| 88.89 | vless | 254.2 | 1.3 | 21.89 | 14.95 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 176.116.33.7 |
| 88.75 | vless | 282.4 | 6.9 | 21.24 | 14.74 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 178.93.212.187 |
| 88.37 | vless | 277.1 | 1.2 | 21.36 | 14.96 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 185.95.231.156 |
| 88.33 | vless | 314.1 | 3.3 | 20.51 | 14.88 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 207.210.125.34 |
| 88.23 | vless | 423.0 | 5.7 | 17.99 | 14.79 | 10.0 | 10.25 | 15.2 | mheidari-all | 40.160.12.168 |
| 88.16 | vless | 307.7 | 5.8 | 20.65 | 14.78 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 173.232.182.70 |
| 87.97 | vless | 299.5 | 8.9 | 20.85 | 14.67 | 10.0 | 10.25 | 15.2 | mheidari-all | 38.64.138.103 |
| 87.51 | shadowsocks | 248.2 | 1.8 | 22.03 | 14.93 | 10.0 | 9.85 | 15.2 | mheidari-all | 176.116.33.18 |
| 87.43 | vless | 283.8 | 4.4 | 21.21 | 14.84 | 10.0 | 10.25 | 14.8 | Au1rxx-base64 | 178.93.212.151 |
| 87.42 | vless | 247.1 | 2.3 | 22.06 | 14.91 | 10.0 | 10.25 | 15.2 | mheidari-all | 67.220.95.238 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.716 | 0.638 | 152 | 1995 | prefer |
| mheidari-all | 0.611 | 0.531 | 928 | 17266 | observe |
| Surfboard-tg-mixed | 0.583 | 0.503 | 294 | 7866 | observe |
| 10ium-ScrapeCategorize-Vless | 0.335 | 1.0 | 1 | 4905 | observe |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1995 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3999 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 9570 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4709 | observe |
| barry-far-vless | 0.255 | None | 0 | 4942 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4244 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| lorenzazy7kenyon-clash | 0.201 | None | 0 | 638 | observe |
| lorenzazy7kenyon-v2ray-base64 | 0.201 | None | 0 | 638 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| speed | status | 403 | 639 |
| test_one_timeout | 15.0s | - | 53 |
| 204 | ProxyError | - | 12 |
| 204 | TimeoutError | - | 8 |
| speed | ClientOSError | - | 1 |
| geo | ProxyError | - | 1 |
| 204 | ClientOSError | - | 1 |
| speed | ProxyError | - | 1 |
| latency-too-low | 25.5ms | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 9 | 11 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
