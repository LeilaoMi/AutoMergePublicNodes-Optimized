# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-01 02:40:16 |
| 运行耗时 | 316.8s |
| 订阅源总数 | 107 |
| 健康订阅源 | 85 |
| 原始节点 | 78875 |
| 去重后节点 | 27523 |
| TCP 可达 | 3000 |
| 真实可用 | 581 |
| Verified 输出 | 55 |
| Global 输出 | 300 |
| All 输出 | 27523 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.9 |
| geo | 1.6 |
| tcp | 84.6 |
| probe | 92.3 |
| real_test | 89.4 |
| china_check | 30.4 |
| write_verified | 0.0 |
| generate | 12.6 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 46449 |
| vmess | 16018 |
| shadowsocks | 9736 |
| trojan | 4331 |
| hysteria2 | 1920 |
| shadowsocksr | 145 |
| http | 114 |
| socks | 79 |
| anytls | 38 |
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
| 92.51 | vless | 197.6 | 0.2 | 23.2 | 14.99 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 205.186.112.19 |
| 92.29 | vless | 203.2 | 2.6 | 23.07 | 14.9 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 67.209.184.133 |
| 91.96 | vless | 220.9 | 0.5 | 22.66 | 14.98 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 172.233.129.179 |
| 91.81 | vless | 227.6 | 0.7 | 22.51 | 14.98 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 172.235.40.143 |
| 91.78 | vless | 226.1 | 2.1 | 22.54 | 14.92 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 172.236.227.60 |
| 91.64 | vless | 230.1 | 3.6 | 22.45 | 14.87 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 172.233.129.172 |
| 91.53 | vless | 232.6 | 4.7 | 22.39 | 14.82 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 172.233.142.149 |
| 91.33 | vless | 248.2 | 0.5 | 22.03 | 14.98 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 172.236.238.71 |
| 90.51 | shadowsocks | 201.9 | 0.7 | 23.11 | 14.97 | 10.0 | 12.01 | 15.42 | Au1rxx-base64 | 108.181.9.202 |
| 90.44 | shadowsocks | 216.2 | 2.5 | 22.77 | 14.91 | 9.83 | 12.01 | 15.42 | Au1rxx-base64 | 169.197.142.68 |
| 90.05 | vless | 223.7 | 17.1 | 22.6 | 14.36 | 8.77 | 8.9 | 15.42 | Au1rxx-base64 | 172.235.32.253 |
| 89.83 | shadowsocks | 197.5 | 4.2 | 23.21 | 14.84 | 8.85 | 12.01 | 15.42 | Au1rxx-base64 | 95.215.201.18 |
| 89.79 | vless | 239.5 | 13.8 | 22.23 | 14.48 | 8.76 | 8.9 | 15.42 | Au1rxx-base64 | 172.235.36.11 |
| 89.67 | vless | 267.1 | 0.9 | 21.59 | 14.97 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 172.236.239.126 |
| 89.6 | vless | 212.3 | 1.0 | 22.86 | 14.96 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 172.233.139.98 |
| 89.14 | http | 224.5 | 3.2 | 22.58 | 14.88 | 0.0 | 14.48 | 19.7 | ermaozi | 172.64.69.89 |
| 88.49 | http | 255.5 | 1.2 | 21.86 | 14.95 | 0.0 | 14.48 | 19.7 | ermaozi | 172.64.68.89 |
| 87.94 | vless | 230.9 | 6.9 | 22.43 | 14.74 | 10.0 | 8.9 | 15.42 | Au1rxx-base64 | 166.0.25.92 |
| 87.64 | vless | 340.7 | 3.9 | 19.89 | 14.85 | 9.92 | 8.9 | 15.42 | Au1rxx-base64 | 172.235.49.52 |
| 86.19 | vless | 274.6 | 1.6 | 21.42 | 14.94 | 9.69 | 8.9 | 15.42 | Au1rxx-base64 | 15.204.97.219 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.975 | 1.0 | 22 | 420 | prefer |
| Surfboard-tg-mixed | 0.89 | 0.813 | 198 | 8271 | prefer |
| mheidari-all | 0.887 | 0.812 | 117 | 14630 | prefer |
| Au1rxx-base64 | 0.852 | 0.78 | 391 | 1830 | prefer |
| xiaoji235-airport-v2ray-all | 0.391 | 1.0 | 2 | 6752 | observe |
| ripaojiedian-freenode | 0.256 | 1.0 | 1 | 20 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4881 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3998 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12252 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5416 | observe |
| barry-far-vless | 0.255 | None | 0 | 5596 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4461 | observe |
| Au1rxx-clash | 0.248 | None | 0 | 1830 | observe |
| moneyfly1-collectSub | 0.222 | None | 0 | 1164 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 107 |
| speed | ClientOSError | - | 9 |
| speed | TimeoutError | - | 7 |
| 204 | ProxyError | - | 6 |
| cn-block | ClientOSError | - | 5 |
| 204 | TimeoutError | - | 4 |
| cn-block | TimeoutError | - | 4 |
| geo | ProxyError | - | 3 |
| speed | ProxyError | - | 1 |
| 204 | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 78 | 55 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
