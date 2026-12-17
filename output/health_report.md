# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-17 06:12:19 |
| 运行耗时 | 271.8s |
| 订阅源总数 | 87 |
| 健康订阅源 | 86 |
| 原始节点 | 80038 |
| 去重后节点 | 28602 |
| TCP 可达 | 3000 |
| 真实可用 | 862 |
| Verified 输出 | 87 |
| Global 输出 | 300 |
| All 输出 | 28602 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 5.3 |
| geo | 1.4 |
| tcp | 69.2 |
| probe | 67.3 |
| real_test | 112.2 |
| china_check | 7.5 |
| generate | 8.9 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 43009 |
| vmess | 20578 |
| shadowsocks | 10595 |
| trojan | 4087 |
| hysteria2 | 1378 |
| shadowsocksr | 134 |
| http | 127 |
| socks | 49 |
| anytls | 35 |
| tuic | 24 |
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
| 100.0 | vless | 233.7 | 3.3 | 22.37 | 14.87 | 10.0 | 12.76 | 20.0 | Au1rxx-base64 | 173.249.207.201 |
| 98.25 | vless | 261.2 | 2.6 | 21.73 | 14.9 | 10.0 | 12.76 | 20.0 | Au1rxx-base64 | 38.76.150.25 |
| 98.1 | vless | 276.7 | 0.8 | 21.37 | 14.97 | 10.0 | 12.76 | 20.0 | Au1rxx-base64 | 185.215.133.16 |
| 97.88 | vless | 248.0 | 1.5 | 22.04 | 14.94 | 10.0 | 12.76 | 20.0 | Au1rxx-base64 | 45.43.206.160 |
| 97.22 | vless | 306.6 | 0.9 | 20.68 | 14.96 | 10.0 | 12.76 | 20.0 | Au1rxx-base64 | 23.238.110.6 |
| 96.42 | vless | 245.1 | 0.8 | 22.1 | 14.97 | 10.0 | 12.76 | 20.0 | Au1rxx-base64 | 176.126.194.7 |
| 96.21 | shadowsocks | 170.2 | 2.3 | 23.84 | 14.91 | 10.0 | 12.96 | 20.0 | Au1rxx-base64 | 188.208.51.18 |
| 95.23 | shadowsocks | 245.5 | 8.9 | 22.1 | 14.67 | 10.0 | 12.96 | 20.0 | Au1rxx-base64 | 137.184.89.151 |
| 94.76 | vless | 235.9 | 2.5 | 22.32 | 14.91 | 9.77 | 12.76 | 20.0 | Au1rxx-base64 | us-lax-01.822997.xyz |
| 94.52 | shadowsocks | 241.8 | 3.1 | 22.18 | 14.88 | 10.0 | 12.96 | 20.0 | Au1rxx-base64 | 176.116.34.18 |
| 93.92 | vless | 339.4 | 1.9 | 19.92 | 14.93 | 9.83 | 12.76 | 20.0 | Au1rxx-base64 | 172.233.129.172 |
| 93.64 | vless | 322.0 | 0.2 | 20.32 | 14.99 | 9.83 | 12.76 | 20.0 | Au1rxx-base64 | 172.235.32.253 |
| 93.57 | shadowsocks | 242.1 | 1.5 | 22.17 | 14.94 | 10.0 | 12.96 | 20.0 | Au1rxx-base64 | 66.163.114.236 |
| 92.64 | shadowsocks | 306.1 | 10.5 | 20.69 | 14.61 | 10.0 | 12.96 | 20.0 | Au1rxx-base64 | 169.150.221.193 |
| 92.63 | trojan | 325.7 | 30.9 | 20.24 | 13.84 | 10.0 | 12.75 | 20.0 | Au1rxx-base64 | 107.174.218.92 |
| 92.22 | vless | 313.6 | 1.6 | 20.52 | 14.94 | 10.0 | 12.76 | 20.0 | Au1rxx-base64 | 20.94.203.228.nip.io |
| 91.94 | shadowsocks | 182.2 | 2.1 | 23.56 | 14.92 | 10.0 | 12.96 | 20.0 | Au1rxx-base64 | 45.86.50.9 |
| 91.63 | shadowsocks | 300.2 | 1.8 | 20.83 | 14.93 | 10.0 | 12.96 | 20.0 | Au1rxx-base64 | 169.197.142.68 |
| 91.44 | shadowsocks | 198.2 | 5.6 | 23.19 | 14.79 | 10.0 | 12.96 | 20.0 | Au1rxx-base64 | 38.143.66.146 |
| 91.43 | shadowsocks | 277.6 | 1.7 | 21.35 | 14.94 | 10.0 | 12.96 | 20.0 | Au1rxx-base64 | 67.220.70.102 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.945 | 362 | 1919 | prefer |
| Surfboard-tg-mixed | 0.892 | 0.814 | 323 | 8219 | prefer |
| mheidari-all | 0.845 | 0.766 | 334 | 15579 | prefer |
| xiaoji235-airport-v2ray-all | 0.335 | 1.0 | 1 | 6732 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4848 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3993 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12451 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5094 | observe |
| barry-far-vless | 0.255 | None | 0 | 5372 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4578 | observe |
| Au1rxx-clash | 0.252 | None | 0 | 1919 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| barry-far-Sub2 | 0.195 | None | 0 | 500 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 101 |
| 204 | ProxyError | - | 17 |
| speed | TimeoutError | - | 10 |
| 204 | TimeoutError | - | 8 |
| speed | ClientOSError | - | 5 |
| cn-block | ClientOSError | - | 5 |
| cn-block | TimeoutError | - | 3 |
| 204 | ClientOSError | - | 2 |
| geo | ClientOSError | - | 2 |
| cn-block | ProxyError | - | 2 |
| geo | TimeoutError | - | 2 |
| geo | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | True | 87 | 11 | 0.5 |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
