# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-11-29 20:46:28 |
| 运行耗时 | 302.1s |
| 订阅源总数 | 107 |
| 健康订阅源 | 86 |
| 原始节点 | 78094 |
| 去重后节点 | 27068 |
| TCP 可达 | 3000 |
| 真实可用 | 343 |
| Verified 输出 | 35 |
| Global 输出 | 300 |
| All 输出 | 27068 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.6 |
| geo | 1.6 |
| tcp | 81.7 |
| probe | 92.1 |
| real_test | 81.1 |
| china_check | 24.6 |
| write_verified | 0.0 |
| generate | 14.4 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 46232 |
| vmess | 15214 |
| shadowsocks | 9607 |
| trojan | 4985 |
| hysteria2 | 1610 |
| shadowsocksr | 145 |
| http | 132 |
| socks | 85 |
| anytls | 39 |
| hysteria | 33 |
| tuic | 12 |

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
| 89.11 | shadowsocks | 283.8 | 6.4 | 21.21 | 14.76 | 10.0 | 11.55 | 15.64 | Au1rxx-base64 | 37.19.198.243 |
| 88.26 | shadowsocks | 287.2 | 4.9 | 21.13 | 14.82 | 10.0 | 11.55 | 15.64 | Au1rxx-base64 | 37.19.198.244 |
| 87.9 | shadowsocks | 285.0 | 10.4 | 21.18 | 14.61 | 10.0 | 11.55 | 15.64 | Au1rxx-base64 | 37.19.198.236 |
| 86.92 | shadowsocks | 389.3 | 1.1 | 18.77 | 14.96 | 10.0 | 11.55 | 15.64 | Au1rxx-base64 | 156.146.38.168 |
| 86.86 | http | 283.0 | 28.5 | 21.23 | 13.93 | 0.0 | 14.48 | 19.72 | ermaozi | 172.64.69.89 |
| 85.59 | shadowsocks | 290.6 | 0.2 | 21.05 | 14.99 | 10.0 | 11.55 | 15.64 | Au1rxx-base64 | 173.244.56.9 |
| 85.4 | shadowsocks | 304.1 | 3.6 | 20.74 | 14.87 | 10.0 | 11.55 | 15.64 | Au1rxx-base64 | 193.151.163.18 |
| 84.79 | shadowsocks | 459.8 | 1.0 | 17.14 | 14.96 | 10.0 | 11.55 | 15.64 | Au1rxx-base64 | 185.230.230.18 |
| 84.53 | shadowsocks | 293.0 | 11.0 | 20.99 | 14.59 | 10.0 | 11.55 | 15.64 | Au1rxx-base64 | 156.146.38.170 |
| 84.16 | hysteria2 | 273.6 | 6.9 | 21.44 | 14.74 | 0.0 | 13.64 | 15.34 | mheidari-all | 206.189.229.48 |
| 83.93 | vless | 398.6 | 2.4 | 18.55 | 14.91 | 10.0 | 8.7 | 15.64 | Au1rxx-base64 | 169.40.42.74 |
| 83.56 | shadowsocks | 282.3 | 7.1 | 21.24 | 14.73 | 10.0 | 11.55 | 15.64 | Au1rxx-base64 | 37.19.198.160 |
| 83.08 | shadowsocks | 333.1 | 2.3 | 20.07 | 14.91 | 4.91 | 11.55 | 15.64 | Au1rxx-base64 | 156.146.38.169 |
| 83.08 | vless | 425.6 | 9.9 | 17.93 | 14.63 | 9.03 | 8.7 | 15.64 | Au1rxx-base64 | 169.40.42.168 |
| 82.97 | vless | 431.9 | 0.6 | 17.78 | 14.98 | 9.03 | 8.7 | 15.64 | Au1rxx-base64 | 169.40.42.202 |
| 82.78 | http | 296.3 | 7.9 | 20.92 | 14.7 | 0.0 | 14.48 | 19.72 | ermaozi | 38.95.111.226 |
| 82.67 | http | 304.2 | 1.9 | 20.74 | 14.93 | 0.0 | 14.48 | 19.72 | ermaozi | 138.199.35.200 |
| 82.46 | hysteria2 | 280.6 | 0.2 | 21.28 | 14.99 | 6.45 | 13.64 | 15.64 | Au1rxx-base64 | 8.209.247.109 |
| 82.32 | shadowsocks | 451.3 | 7.8 | 17.33 | 14.71 | 10.0 | 11.55 | 15.64 | Au1rxx-base64 | 45.86.51.18 |
| 81.13 | vless | 440.7 | 3.6 | 17.58 | 14.87 | 7.62 | 8.7 | 15.64 | Au1rxx-base64 | 169.40.42.229 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.986 | 1.0 | 30 | 442 | prefer |
| Au1rxx-base64 | 0.848 | 0.783 | 115 | 1751 | prefer |
| mheidari-all | 0.741 | 0.664 | 116 | 14300 | prefer |
| Surfboard-tg-mixed | 0.682 | 0.602 | 244 | 8271 | observe |
| MatinGhanbari-all-sub | 0.391 | 1.0 | 2 | 3997 | observe |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6752 | observe |
| ninja-vless | 0.327 | 1.0 | 1 | 1791 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4864 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 11937 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5416 | observe |
| barry-far-vless | 0.255 | None | 0 | 5597 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4407 | observe |
| Au1rxx-clash | 0.245 | None | 0 | 1751 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 107 |
| speed | ClientOSError | - | 23 |
| speed | TimeoutError | - | 8 |
| cn-block | ClientOSError | - | 6 |
| 204 | TimeoutError | - | 5 |
| 204 | ProxyError | - | 4 |
| cn-block | ProxyError | - | 3 |
| cn-block | TimeoutError | - | 3 |
| 204 | ClientOSError | - | 1 |
| geo | TimeoutError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 57 | 35 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
