# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-29 07:29:26 |
| 运行耗时 | 293.5s |
| 订阅源总数 | 89 |
| 健康订阅源 | 86 |
| 原始节点 | 76844 |
| 去重后节点 | 26634 |
| TCP 可达 | 3000 |
| 真实可用 | 1110 |
| Verified 输出 | 2 |
| Global 输出 | 300 |
| All 输出 | 26634 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 4.7 |
| geo | 1.5 |
| tcp | 58.9 |
| probe | 67.9 |
| real_test | 117.1 |
| china_check | 34.4 |
| write_verified | 0.0 |
| generate | 9.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42658 |
| vmess | 15125 |
| shadowsocks | 13382 |
| trojan | 3153 |
| hysteria2 | 1379 |
| http | 780 |
| shadowsocksr | 193 |
| socks | 86 |
| hysteria | 39 |
| anytls | 28 |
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
| 87.82 | vless | 244.5 | 1.2 | 22.12 | 14.96 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 173.232.182.142 |
| 87.79 | vless | 242.6 | 2.9 | 22.16 | 14.89 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 173.232.182.16 |
| 87.59 | vless | 251.5 | 3.0 | 21.96 | 14.89 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 173.232.182.169 |
| 87.46 | vless | 260.8 | 0.6 | 21.74 | 14.98 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 173.232.182.151 |
| 87.44 | vless | 260.1 | 1.6 | 21.76 | 14.94 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 173.232.182.88 |
| 87.4 | vless | 262.0 | 1.4 | 21.71 | 14.95 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 185.215.133.7 |
| 87.31 | vless | 262.0 | 3.7 | 21.71 | 14.86 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 173.232.182.124 |
| 87.28 | vless | 259.6 | 6.0 | 21.77 | 14.77 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 173.232.182.25 |
| 87.27 | vless | 258.9 | 6.8 | 21.79 | 14.74 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 173.232.182.79 |
| 87.02 | vless | 271.8 | 5.6 | 21.49 | 14.79 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 173.232.182.61 |
| 86.87 | vless | 273.6 | 8.4 | 21.45 | 14.68 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 185.215.133.16 |
| 86.71 | vless | 246.0 | 2.4 | 22.08 | 14.91 | 8.98 | 7.88 | 12.86 | Au1rxx-base64 | 142.214.215.218 |
| 86.42 | vless | 261.2 | 1.5 | 21.73 | 14.95 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 38.64.138.51 |
| 86.26 | vless | 267.8 | 0.6 | 21.58 | 14.98 | 8.96 | 7.88 | 12.86 | Au1rxx-base64 | 173.232.182.70 |
| 84.89 | vless | 240.2 | 1.8 | 22.22 | 14.93 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 38.128.66.160 |
| 84.78 | vless | 305.8 | 1.0 | 20.7 | 14.96 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 188.208.48.16 |
| 84.5 | vless | 314.0 | 7.1 | 20.51 | 14.73 | 8.52 | 7.88 | 12.86 | Au1rxx-base64 | 154.40.137.87 |
| 84.1 | vless | 315.0 | 0.7 | 20.49 | 14.97 | 10.0 | 7.88 | 11.5 | mheidari-all | 45.86.51.16 |
| 83.93 | vless | 281.0 | 2.2 | 21.27 | 14.92 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 92.113.194.16 |
| 83.8 | vless | 280.9 | 0.4 | 21.28 | 14.98 | 10.0 | 7.88 | 12.86 | Au1rxx-base64 | 92.113.194.7 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.73 | 0.651 | 647 | 1995 | prefer |
| mheidari-all | 0.705 | 0.626 | 1050 | 16921 | prefer |
| Surfboard-tg-mixed | 0.651 | 0.574 | 47 | 7843 | observe |
| ripaojiedian-freenode | 0.312 | 1.0 | 2 | 29 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4633 | observe |
| Au1rxx-clash | 0.255 | None | 0 | 1995 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3999 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 9107 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 4746 | observe |
| barry-far-vless | 0.255 | None | 0 | 4937 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4218 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| peasoft-NoMoreWalls | 0.215 | 0.5 | 2 | 197 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| xiaoji235-airport-v2ray-all | 0.207 | 0.0 | 1 | 6732 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| speed | status | 403 | 601 |
| test_one_timeout | 15.0s | - | 23 |
| 204 | ProxyError | - | 10 |
| speed | TimeoutError | - | 7 |
| 204 | TimeoutError | - | 3 |
| 204 | ClientOSError | - | 2 |
| geo | TimeoutError | - | 1 |
| geo | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 3 | 2 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
