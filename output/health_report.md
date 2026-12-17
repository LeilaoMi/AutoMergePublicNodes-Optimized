# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-17 13:16:25 |
| 运行耗时 | 304.9s |
| 订阅源总数 | 87 |
| 健康订阅源 | 86 |
| 原始节点 | 80222 |
| 去重后节点 | 28669 |
| TCP 可达 | 3000 |
| 真实可用 | 787 |
| Verified 输出 | 87 |
| Global 输出 | 300 |
| All 输出 | 28669 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 8.9 |
| geo | 1.6 |
| tcp | 63.9 |
| probe | 89.5 |
| real_test | 95.7 |
| china_check | 33.1 |
| generate | 12.1 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42921 |
| vmess | 20764 |
| shadowsocks | 10726 |
| trojan | 4044 |
| hysteria2 | 1349 |
| shadowsocksr | 138 |
| http | 127 |
| socks | 69 |
| anytls | 36 |
| tuic | 26 |
| hysteria | 22 |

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
| 93.73 | hysteria2 | 345.2 | 0.3 | 19.79 | 14.99 | 9.91 | 11.79 | 20.0 | Au1rxx-base64 | 129.146.93.145 |
| 93.23 | vless | 297.0 | 20.0 | 20.9 | 14.25 | 10.0 | 9.81 | 20.0 | Au1rxx-base64 | 45.43.206.160 |
| 92.93 | vless | 374.0 | 0.2 | 19.12 | 14.99 | 10.0 | 9.81 | 20.0 | Au1rxx-base64 | 173.249.207.201 |
| 92.62 | vless | 332.0 | 13.9 | 20.09 | 14.48 | 10.0 | 9.81 | 20.0 | Au1rxx-base64 | 38.76.150.25 |
| 92.58 | shadowsocks | 275.6 | 1.8 | 21.4 | 14.93 | 10.0 | 13.77 | 20.0 | Au1rxx-base64 | 67.220.70.102 |
| 92.55 | shadowsocks | 183.1 | 6.9 | 23.54 | 14.74 | 10.0 | 13.77 | 20.0 | Au1rxx-base64 | 45.86.50.9 |
| 92.33 | trojan | 330.9 | 16.7 | 20.12 | 14.37 | 10.0 | 12.95 | 20.0 | Au1rxx-base64 | 107.174.218.92 |
| 92.22 | vless | 332.2 | 18.0 | 20.09 | 14.33 | 10.0 | 9.81 | 20.0 | Au1rxx-base64 | 23.238.110.6 |
| 91.32 | shadowsocks | 230.5 | 4.4 | 22.44 | 14.83 | 9.98 | 13.77 | 20.0 | Au1rxx-base64 | 167.88.61.58 |
| 91.04 | shadowsocks | 297.7 | 0.4 | 20.89 | 14.98 | 10.0 | 13.77 | 20.0 | Au1rxx-base64 | 66.163.114.236 |
| 90.95 | shadowsocks | 230.6 | 5.4 | 22.44 | 14.8 | 10.0 | 13.77 | 20.0 | Au1rxx-base64 | 82.102.30.34 |
| 90.78 | shadowsocks | 228.4 | 0.8 | 22.49 | 14.97 | 10.0 | 13.77 | 20.0 | Au1rxx-base64 | 176.126.192.18 |
| 90.74 | shadowsocks | 236.0 | 2.7 | 22.32 | 14.9 | 10.0 | 13.77 | 20.0 | Au1rxx-base64 | 176.126.194.27 |
| 90.64 | shadowsocks | 362.8 | 0.5 | 19.38 | 14.98 | 10.0 | 13.77 | 20.0 | Au1rxx-base64 | 169.150.221.193 |
| 90.26 | shadowsocks | 233.5 | 1.4 | 22.37 | 14.95 | 10.0 | 13.77 | 20.0 | Au1rxx-base64 | 158.173.4.209 |
| 89.92 | hysteria2 | 305.3 | 0.4 | 20.71 | 14.99 | 7.2 | 11.79 | 20.0 | Au1rxx-base64 | 129.153.202.120 |
| 89.91 | vless | 317.0 | 72.3 | 20.44 | 12.29 | 10.0 | 9.81 | 20.0 | Au1rxx-base64 | 176.126.194.7 |
| 89.38 | shadowsocks | 313.3 | 1.4 | 20.53 | 14.95 | 9.74 | 13.77 | 20.0 | Au1rxx-base64 | 38.68.134.94 |
| 89.33 | shadowsocks | 247.3 | 48.0 | 22.05 | 13.2 | 10.0 | 13.77 | 20.0 | Au1rxx-base64 | 167.88.61.61 |
| 89.15 | shadowsocks | 283.9 | 5.5 | 21.21 | 14.79 | 10.0 | 13.77 | 20.0 | Au1rxx-base64 | 169.197.142.38 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.938 | 406 | 1940 | prefer |
| mheidari-all | 0.952 | 0.876 | 209 | 15579 | prefer |
| Surfboard-tg-mixed | 0.879 | 0.801 | 277 | 8333 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4675 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3994 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12615 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5152 | observe |
| barry-far-vless | 0.255 | None | 0 | 5307 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4595 | observe |
| Au1rxx-clash | 0.253 | None | 0 | 1940 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| barry-far-Sub2 | 0.195 | None | 0 | 500 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 79 |
| speed | TimeoutError | - | 13 |
| cn-block | TimeoutError | - | 5 |
| 204 | ClientOSError | - | 3 |
| cn-block | ClientOSError | - | 3 |
| speed | ClientOSError | - | 2 |
| 204 | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | True | 87 | 19 | 0.5 |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
