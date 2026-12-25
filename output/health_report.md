# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-25 06:32:52 |
| 运行耗时 | 337.1s |
| 订阅源总数 | 89 |
| 健康订阅源 | 86 |
| 原始节点 | 83033 |
| 去重后节点 | 30444 |
| TCP 可达 | 3000 |
| 真实可用 | 1470 |
| Verified 输出 | 4 |
| Global 输出 | 300 |
| All 输出 | 30444 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 8.3 |
| geo | 1.6 |
| tcp | 57.0 |
| probe | 99.4 |
| real_test | 127.8 |
| china_check | 26.5 |
| write_verified | 0.0 |
| generate | 16.5 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 41537 |
| vmess | 22542 |
| shadowsocks | 13118 |
| trojan | 3929 |
| hysteria2 | 1268 |
| http | 303 |
| shadowsocksr | 172 |
| socks | 80 |
| anytls | 35 |
| hysteria | 26 |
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
| 101.68 | vless | 238.8 | 0.5 | 22.25 | 14.98 | 10.0 | 14.45 | 20.0 | Au1rxx-base64 | 5.161.16.83 |
| 101.53 | vless | 245.4 | 0.5 | 22.1 | 14.98 | 10.0 | 14.45 | 20.0 | Au1rxx-base64 | 5.161.29.23 |
| 101.29 | vless | 249.9 | 4.1 | 21.99 | 14.85 | 10.0 | 14.45 | 20.0 | mheidari-all | 45.86.51.7 |
| 101.24 | vless | 251.9 | 4.4 | 21.95 | 14.84 | 10.0 | 14.45 | 20.0 | mheidari-all | 45.86.51.16 |
| 101.09 | vless | 254.5 | 3.7 | 21.89 | 14.86 | 9.89 | 14.45 | 20.0 | Au1rxx-base64 | 216.106.176.28 |
| 101.03 | vless | 264.9 | 1.3 | 21.64 | 14.95 | 9.99 | 14.45 | 20.0 | Au1rxx-base64 | 162.251.61.199 |
| 100.95 | vless | 268.8 | 1.7 | 21.56 | 14.94 | 10.0 | 14.45 | 20.0 | mheidari-all | 67.220.95.205 |
| 100.51 | vless | 269.6 | 12.8 | 21.54 | 14.52 | 10.0 | 14.45 | 20.0 | mheidari-all | 67.220.95.227 |
| 100.16 | vless | 270.8 | 0.9 | 21.51 | 14.97 | 9.62 | 14.45 | 20.0 | mheidari-all | 38.128.66.160 |
| 99.96 | vless | 273.5 | 25.0 | 21.45 | 14.06 | 10.0 | 14.45 | 20.0 | mheidari-all | 67.220.95.197 |
| 99.9 | vless | 292.7 | 10.1 | 21.0 | 14.62 | 9.83 | 14.45 | 20.0 | Au1rxx-base64 | 176.116.33.7 |
| 99.86 | shadowsocks | 33.1 | 1.4 | 25.0 | 14.95 | 10.0 | 14.41 | 20.0 | mheidari-all | 135.148.42.13 |
| 99.83 | shadowsocks | 54.8 | 2.0 | 25.0 | 14.92 | 10.0 | 14.41 | 20.0 | mheidari-all | 79.127.248.80 |
| 99.7 | vless | 276.0 | 0.2 | 21.39 | 14.99 | 9.99 | 14.45 | 20.0 | Au1rxx-base64 | 176.116.32.16 |
| 99.56 | vless | 306.4 | 0.2 | 20.69 | 14.99 | 9.43 | 14.45 | 20.0 | Au1rxx-base64 | 178.93.212.214 |
| 99.34 | vless | 312.5 | 2.1 | 20.54 | 14.92 | 9.43 | 14.45 | 20.0 | Au1rxx-base64 | 178.93.212.61 |
| 99.26 | vless | 279.6 | 0.6 | 21.31 | 14.98 | 9.43 | 14.45 | 20.0 | Au1rxx-base64 | 40.27.216.25 |
| 99.22 | vless | 281.6 | 9.7 | 21.26 | 14.64 | 10.0 | 14.45 | 20.0 | mheidari-all | 38.91.101.149 |
| 99.14 | vless | 272.8 | 3.3 | 21.46 | 14.88 | 9.15 | 14.45 | 20.0 | mheidari-all | 38.64.138.224 |
| 99.13 | vless | 270.5 | 9.2 | 21.52 | 14.65 | 9.51 | 14.45 | 20.0 | Au1rxx-base64 | 195.211.98.43 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.976 | 332 | 1992 | prefer |
| mheidari-all | 1.0 | 0.952 | 928 | 19109 | prefer |
| zhangkai | 1.0 | 1.0 | 99 | 264 | prefer |
| Surfboard-tg-mixed | 0.992 | 0.917 | 169 | 7536 | prefer |
| xiaoji235-airport-v2ray-all | 0.391 | 1.0 | 2 | 6732 | observe |
| ermaozi-get_subscribe | 0.328 | 1.0 | 2 | 408 | observe |
| ninja-vless | 0.325 | 1.0 | 1 | 1757 | observe |
| tg-V2SayFree | 0.312 | 1.0 | 2 | 26 | observe |
| ermaozi | 0.273 | 1.0 | 1 | 441 | observe |
| tg-oneclickvpnkeys | 0.257 | 1.0 | 1 | 61 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4835 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1992 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3994 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 13358 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4333 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 35 |
| 204 | ProxyError | - | 12 |
| speed | TimeoutError | - | 11 |
| 204 | TimeoutError | - | 6 |
| geo | TimeoutError | - | 1 |
| 204 | ClientOSError | - | 1 |
| geo | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 4 | 4 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
