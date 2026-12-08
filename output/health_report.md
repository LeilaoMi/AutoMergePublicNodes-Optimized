# AutoNodes 健康报告

## 总览

| 指标 | 数值 |
| --- | --- |
| 版本 | 2.4.0 |
| 更新时间 | 2026-12-08 18:51:29 |
| 运行耗时 | 262.8s |
| 订阅源总数 | 107 |
| 健康订阅源 | 86 |
| 原始节点 | 79163 |
| 去重后节点 | 28482 |
| TCP 可达 | 3000 |
| 真实可用 | 259 |
| Verified 输出 | 43 |
| Global 输出 | 263 |
| All 输出 | 28482 |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| fetch | 4.7 |
| geo | 1.4 |
| tcp | 74.4 |
| probe | 69.1 |
| real_test | 67.3 |
| china_check | 36.7 |
| write_verified | 0.0 |
| generate | 9.3 |

## 协议分布

| 协议 | 数量 |
| --- | --- |
| vless | 45619 |
| vmess | 17147 |
| shadowsocks | 9869 |
| trojan | 4347 |
| hysteria2 | 1733 |
| shadowsocksr | 143 |
| http | 138 |
| socks | 79 |
| anytls | 45 |
| hysteria | 24 |
| tuic | 19 |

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
| 96.49 | hysteria2 | 232.9 | 4.2 | 22.39 | 14.84 | 10.0 | 14.17 | 18.18 | Au1rxx-base64 | 172.87.24.53 |
| 93.9 | vless | 226.6 | 0.5 | 22.53 | 14.98 | 10.0 | 8.21 | 18.18 | Au1rxx-base64 | 18.144.176.31 |
| 91.25 | shadowsocks | 303.2 | 0.6 | 20.76 | 14.98 | 10.0 | 11.94 | 18.18 | Au1rxx-base64 | 23.150.152.38 |
| 90.93 | vless | 300.8 | 0.6 | 20.82 | 14.98 | 10.0 | 8.21 | 18.18 | Au1rxx-base64 | 38.145.220.193 |
| 90.33 | shadowsocks | 269.2 | 0.7 | 21.55 | 14.98 | 10.0 | 11.94 | 18.18 | Au1rxx-base64 | 95.215.201.18 |
| 90.17 | trojan | 249.9 | 1.9 | 21.99 | 14.93 | 10.0 | 10.0 | 18.18 | Au1rxx-base64 | 176.122.173.224 |
| 89.6 | shadowsocks | 248.1 | 2.9 | 22.03 | 14.89 | 10.0 | 11.94 | 18.18 | Au1rxx-base64 | 108.181.9.202 |
| 89.53 | shadowsocks | 310.3 | 4.8 | 20.6 | 14.82 | 10.0 | 11.94 | 18.18 | Au1rxx-base64 | 137.184.89.151 |
| 89.49 | vless | 291.2 | 4.7 | 21.04 | 14.83 | 10.0 | 8.21 | 18.18 | Au1rxx-base64 | 179.254.92.134 |
| 88.26 | vless | 295.1 | 10.4 | 20.95 | 14.61 | 10.0 | 8.21 | 18.18 | Au1rxx-base64 | 172.233.129.172 |
| 88.25 | vless | 202.6 | 1.9 | 23.09 | 14.93 | 10.0 | 8.21 | 18.18 | Au1rxx-base64 | 15.204.97.219 |
| 88.0 | vless | 396.3 | 0.8 | 18.6 | 14.97 | 8.04 | 8.21 | 18.18 | Au1rxx-base64 | 148.135.86.162 |
| 87.47 | vless | 243.6 | 1.7 | 22.14 | 14.94 | 10.0 | 8.21 | 18.18 | Au1rxx-base64 | 104.17.154.249 |
| 87.4 | vless | 356.7 | 3.3 | 19.52 | 14.88 | 10.0 | 8.21 | 18.18 | Au1rxx-base64 | 172.235.32.253 |
| 87.25 | vless | 315.5 | 2.8 | 20.47 | 14.89 | 10.0 | 8.21 | 18.18 | Au1rxx-base64 | 198.46.152.61 |
| 86.92 | vless | 335.1 | 6.3 | 20.02 | 14.76 | 10.0 | 8.21 | 18.18 | Au1rxx-base64 | 172.235.50.209 |
| 86.42 | shadowsocks | 280.6 | 0.2 | 21.28 | 14.99 | 9.97 | 11.94 | 18.18 | Au1rxx-base64 | 173.244.56.9 |
| 86.19 | vless | 340.9 | 0.3 | 19.89 | 14.99 | 10.0 | 8.21 | 18.18 | Au1rxx-base64 | 192.255.149.219 |
| 85.91 | shadowsocks | 345.7 | 0.8 | 19.78 | 14.97 | 10.0 | 11.94 | 18.18 | Au1rxx-base64 | 108.181.88.2 |
| 85.8 | vless | 302.0 | 1.2 | 20.79 | 14.96 | 9.98 | 8.21 | 18.18 | Au1rxx-base64 | 104.19.56.65 |

## 来源质量排行

| 来源 | 评分 | 通过率 | 测试数 | 解析节点 | 建议 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.923 | 0.857 | 210 | 1739 | prefer |
| ermaozi | 0.837 | 1.0 | 16 | 384 | prefer |
| mheidari-all | 0.551 | 0.471 | 119 | 15261 | observe |
| tg-LonUp_M | 0.446 | 1.0 | 5 | 172 | observe |
| tg-oneclickvpnkeys | 0.404 | 1.0 | 4 | 106 | observe |
| Surfboard-tg-mixed | 0.4 | 0.75 | 4 | 8334 | observe |
| ermaozi-get_subscribe | 0.269 | 1.0 | 1 | 347 | observe |
| 10ium-ScrapeCategorize-Vless | 0.255 | None | 0 | 4804 | observe |
| MatinGhanbari-all-sub | 0.255 | None | 0 | 3999 | observe |
| SoliSpirit-all | 0.255 | None | 0 | 12253 | observe |
| Surfboard-tg-vless | 0.255 | None | 0 | 5244 | observe |
| barry-far-vless | 0.255 | None | 0 | 5458 | observe |
| xiaoji235-airport-v2ray-all | 0.255 | None | 0 | 6752 | observe |
| ninja-vless | 0.247 | None | 0 | 1791 | observe |
| Au1rxx-clash | 0.245 | None | 0 | 1739 | observe |

## 真实测试失败原因

| 目标 | 原因 | 状态/值 | 数量 |
| --- | --- | --- | --- |
| test_one_timeout | 15.0s | - | 67 |
| 204 | TimeoutError | - | 7 |
| 204 | ProxyError | - | 5 |
| speed | TimeoutError | - | 4 |
| cn-block | ProxyError | - | 4 |
| cn-block | TimeoutError | - | 3 |
| 204 | ClientOSError | - | 2 |
| geo | ClientOSError | - | 2 |
| cn-block | ClientOSError | - | 1 |

## 输出保护

| 前缀 | 是否保留旧输出 | 上一轮数量 | 本轮建议数量 | 保护比例 |
| --- | --- | --- | --- | --- |
| verified | False | 54 | 43 | - |
| global | False | 300 | 263 | - |

---

此文件由 `core.report.write_health_report()` 自动生成。
