# AutoNodes 每日报告

生成时间：2026-12-16 21:41:17

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 79243 |
| 去重后节点数 | 28146 |
| TCP 可达数 | 3000 |
| 真测通过数 | 554 |
| verified 输出数 | 87 |
| global 输出数 | 300 |
| all 输出数 | 28146 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 20.5 |
| fetch | 6.9 |
| generate | 14.6 |
| geo | 1.7 |
| probe | 104.5 |
| real_test | 89.3 |
| tcp | 72.6 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| hysteria2 | 13 | 11 | 2 | 84.6% |
| shadowsocks | 344 | 298 | 46 | 86.6% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 18 | 16 | 2 | 88.9% |
| vless | 266 | 227 | 39 | 85.3% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 56 |
| speed:TimeoutError | 10 |
| 204:ProxyError | 8 |
| speed:ClientOSError | 3 |
| cn-block:ClientOSError | 3 |
| 204:ClientOSError | 3 |
| 204:TimeoutError | 2 |
| geo:TimeoutError | 2 |
| cn-block:ProxyError | 1 |
| cn-block:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4841 |
| TimeoutError | 3414 |
| ConnectionRefusedError | 874 |
| OSError | 239 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 279 | 0.95 | 1924 |
| Surfboard-tg-mixed | 0.879 | prefer | 271 | 0.801 | 8250 |
| mheidari-all | 0.833 | prefer | 87 | 0.759 | 14831 |
| SoliSpirit-all | 0.48 | observe | 4 | 1.0 | 12272 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ermaozi-get_subscribe | 0.271 | observe | 1 | 1.0 | 399 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4848 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3993 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5220 |
| barry-far-vless | 0.255 | observe | 0 | None | 5431 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 10 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 8 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.759 | 66 | 21 | 87 |
| Surfboard-tg-mixed | 0.801 | 217 | 54 | 271 |
| Au1rxx-base64 | 0.95 | 265 | 14 | 279 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| SoliSpirit-all | 1.0 | 4 | 0 | 4 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14831 | yes | 6.3 | 0 |
| SoliSpirit-all | 12272 | yes | 5.87 | 0 |
| Surfboard-tg-mixed | 8250 | yes | 5.42 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.49 | 0 |
| barry-far-vless | 5431 | yes | 3.91 | 0 |
| Surfboard-tg-vless | 5220 | yes | 4.32 | 0 |
| 10ium-ScrapeCategorize-Vless | 4848 | yes | 4.12 | 0 |
| mahdibland-V2RayAggregator | 4578 | yes | 2.14 | 0 |
| MatinGhanbari-all-sub | 3993 | yes | 4.39 | 0 |
| Au1rxx-base64 | 1924 | yes | 1.75 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 56 |
| 204 | 13 |
| speed | 13 |
| cn-block | 5 |
| geo | 2 |
