# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-29 09:53:36 |
| 运行耗时 | 335.8s |
| 订阅源总数 | 86 |
| 健康订阅源 | 86 |
| 原始节点 | 76784 |
| 去重后节点 | 26614 |
| TCP 可达 | 3000 |
| 真实可用 | 1192 |
| Verified 输出 | 9 |
| Global 输出 | 300 |
| All 输出 | 26614 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 6.6 |
| geo | 1.6 |
| tcp | 60.8 |
| probe | 89.7 |
| real_test | 136.9 |
| china_check | 27.7 |
| write_verified | 0.0 |
| generate | 12.5 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42872 |
| vmess | 15169 |
| shadowsocks | 13336 |
| trojan | 3149 |
| hysteria2 | 1371 |
| http | 569 |
| shadowsocksr | 153 |
| socks | 81 |
| hysteria | 39 |
| anytls | 24 |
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
| 91.37 | vless | 240.8 | 0.5 | 22.2 | 14.98 | 10.0 | 9.59 | 14.6 | Au1rxx-base64 | 142.214.215.218 |
| 90.88 | vless | 261.5 | 0.9 | 21.72 | 14.97 | 10.0 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.70 |
| 89.21 | vless | 241.0 | 3.8 | 22.2 | 14.86 | 7.96 | 9.59 | 14.6 | Au1rxx-base64 | 38.64.138.51 |
| 89.04 | vless | 252.0 | 8.0 | 21.95 | 14.7 | 8.2 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.61 |
| 89.0 | vless | 249.0 | 4.0 | 22.01 | 14.85 | 7.95 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.16 |
| 89.0 | vless | 257.7 | 5.8 | 21.81 | 14.78 | 8.22 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.169 |
| 88.96 | vless | 251.1 | 3.3 | 21.97 | 14.88 | 7.92 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.79 |
| 88.9 | vless | 270.3 | 0.3 | 21.52 | 14.99 | 8.2 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.133 |
| 88.85 | vless | 259.9 | 1.9 | 21.76 | 14.93 | 7.97 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.142 |
| 88.73 | vless | 259.9 | 3.7 | 21.76 | 14.86 | 7.92 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.43 |
| 88.73 | vless | 264.4 | 1.4 | 21.66 | 14.95 | 7.93 | 9.59 | 14.6 | Au1rxx-base64 | 185.215.133.7 |
| 88.7 | vless | 264.2 | 2.8 | 21.66 | 14.9 | 7.95 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.88 |
| 88.63 | vless | 261.3 | 3.2 | 21.73 | 14.88 | 7.83 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.151 |
| 88.57 | vless | 266.3 | 0.2 | 21.61 | 14.99 | 10.0 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.178 |
| 88.29 | vless | 277.4 | 5.2 | 21.36 | 14.81 | 7.93 | 9.59 | 14.6 | Au1rxx-base64 | 173.249.164.7 |
| 88.04 | vless | 251.5 | 0.1 | 21.96 | 15.0 | 7.92 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.160 |
| 87.52 | vless | 317.5 | 1.3 | 20.43 | 14.95 | 7.95 | 9.59 | 14.6 | Au1rxx-base64 | 173.232.182.25 |
| 87.32 | vless | 251.3 | 1.2 | 21.96 | 14.95 | 10.0 | 9.59 | 14.1 | mheidari-all | 38.64.138.149 |
| 87.29 | vless | 269.7 | 11.8 | 21.54 | 14.56 | 10.0 | 9.59 | 14.6 | Au1rxx-base64 | 67.220.73.115 |
| 87.04 | vless | 299.0 | 0.3 | 20.86 | 14.99 | 10.0 | 9.59 | 14.6 | Au1rxx-base64 | 178.93.212.133 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.767 | 0.696 | 46 | 7843 | prefer |
| mheidari-all | 0.76 | 0.68 | 1061 | 16921 | prefer |
| Au1rxx-base64 | 0.74 | 0.66 | 648 | 1995 | prefer |
| ermaozi-get_subscribe | 0.256 | 0.333 | 9 | 563 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4905 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1995 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 9108 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4746 | observe |
| barry-far-vless | 0.255 | None | 0 | 4937 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4244 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6732 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| peasoft-NoMoreWalls | 0.215 | 0.5 | 2 | 197 | observe |
| tg-LonUp_M | 0.213 | 0.5 | 2 | 142 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| speed | status | 403 | 603 |
| test_one_timeout | 15.0s | - | 30 |
| speed | TimeoutError | - | 10 |
| 204 | ProxyError | - | 5 |
| 204 | TimeoutError | - | 3 |
| speed | ProxyError | - | 3 |
| speed | ClientOSError | - | 2 |
| geo | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 2 | 9 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
