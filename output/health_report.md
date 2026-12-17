# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-17 19:46:33 |
| 运行耗时 | 331.7s |
| 订阅源总数 | 87 |
| 健康订阅源 | 86 |
| 原始节点 | 79866 |
| 去重后节点 | 28357 |
| TCP 可达 | 3000 |
| 真实可用 | 871 |
| Verified 输出 | 77 |
| Global 输出 | 300 |
| All 输出 | 28357 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 9.1 |
| geo | 1.6 |
| tcp | 60.8 |
| probe | 93.0 |
| real_test | 122.0 |
| china_check | 32.5 |
| write_verified | 0.0 |
| generate | 12.6 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 42343 |
| vmess | 20825 |
| shadowsocks | 10934 |
| trojan | 4055 |
| hysteria2 | 1314 |
| shadowsocksr | 142 |
| http | 127 |
| socks | 46 |
| anytls | 32 |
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
| 98.42 | vless | 197.0 | 5.9 | 23.22 | 14.78 | 10.0 | 10.42 | 20.0 | Au1rxx-base64 | 176.126.194.7 |
| 98.37 | shadowsocks | 183.2 | 1.0 | 23.54 | 14.96 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 176.116.34.18 |
| 98.29 | vless | 209.1 | 1.9 | 22.94 | 14.93 | 10.0 | 10.42 | 20.0 | Au1rxx-base64 | 38.145.220.193 |
| 98.29 | vless | 210.2 | 1.0 | 22.91 | 14.96 | 10.0 | 10.42 | 20.0 | Au1rxx-base64 | 45.43.206.160 |
| 97.28 | shadowsocks | 182.9 | 3.5 | 23.54 | 14.87 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 176.126.194.27 |
| 97.27 | shadowsocks | 183.1 | 3.7 | 23.54 | 14.86 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 167.88.61.6 |
| 97.26 | shadowsocks | 181.8 | 4.8 | 23.57 | 14.82 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 176.126.192.18 |
| 97.02 | shadowsocks | 193.9 | 3.7 | 23.29 | 14.86 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 176.116.34.9 |
| 97.02 | shadowsocks | 241.9 | 0.9 | 22.18 | 14.97 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 67.220.70.102 |
| 96.66 | trojan | 293.9 | 3.6 | 20.98 | 14.86 | 10.0 | 13.42 | 20.0 | Au1rxx-base64 | 107.174.218.92 |
| 96.51 | vless | 281.9 | 4.2 | 21.25 | 14.84 | 10.0 | 10.42 | 20.0 | Au1rxx-base64 | 23.238.110.6 |
| 96.35 | shadowsocks | 223.2 | 3.5 | 22.61 | 14.87 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 169.197.142.38 |
| 96.35 | vless | 291.2 | 3.0 | 21.04 | 14.89 | 10.0 | 10.42 | 20.0 | Au1rxx-base64 | 38.76.150.25 |
| 96.31 | shadowsocks | 195.0 | 21.9 | 23.26 | 14.18 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 158.173.4.209 |
| 96.19 | shadowsocks | 231.5 | 2.7 | 22.42 | 14.9 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 45.86.50.9 |
| 96.09 | shadowsocks | 250.9 | 2.4 | 21.97 | 14.91 | 8.84 | 14.37 | 20.0 | Au1rxx-base64 | 108.181.9.202 |
| 95.8 | vless | 227.2 | 3.7 | 22.52 | 14.86 | 10.0 | 10.42 | 20.0 | Au1rxx-base64 | 176.116.34.7 |
| 95.79 | shadowsocks | 290.9 | 3.2 | 21.04 | 14.88 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 169.150.221.193 |
| 95.72 | vless | 317.3 | 3.4 | 20.43 | 14.87 | 10.0 | 10.42 | 20.0 | Au1rxx-base64 | 173.249.207.201 |
| 95.53 | shadowsocks | 251.4 | 7.9 | 21.96 | 14.7 | 10.0 | 14.37 | 20.0 | Au1rxx-base64 | 167.88.61.119 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | 0.938 | 450 | 1947 | prefer |
| mheidari-all | 0.921 | 0.845 | 206 | 15346 | prefer |
| Surfboard-tg-mixed | 0.85 | 0.771 | 354 | 8208 | prefer |
| xiaoji235-airport-v2ray-all | 0.391 | 1.0 | 2 | 6732 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4675 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3994 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12724 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5081 | observe |
| barry-far-vless | 0.255 | None | 0 | 5287 | observe |
| mahdibland-V2RayAggregator | 0.255 | None | 0 | 4595 | observe |
| Au1rxx-clash | 0.253 | None | 0 | 1947 | observe |
| ninja-vless | 0.245 | None | 0 | 1757 | observe |
| moneyfly1-collectSub | 0.22 | None | 0 | 1127 | observe |
| 10ium-HighSpeed | 0.209 | None | 0 | 839 | observe |
| barry-far-Sub2 | 0.195 | None | 0 | 495 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 83 |
| speed | TimeoutError | - | 23 |
| 204 | ProxyError | - | 7 |
| cn-block | TimeoutError | - | 6 |
| 204 | TimeoutError | - | 5 |
| cn-block | ClientOSError | - | 5 |
| 204 | ClientOSError | - | 4 |
| speed | ClientOSError | - | 4 |
| cn-block | ProxyError | - | 2 |
| geo | TimeoutError | - | 1 |
| speed | ProxyError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 70 | 77 | - |
| global | False | 300 | 300 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
