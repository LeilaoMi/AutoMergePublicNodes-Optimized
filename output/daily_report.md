# AutoNodes 每日报告

生成时间：2026-12-16 17:51:38

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 2/85 |
| 原始节点数 | 79191 |
| 去重后节点数 | 28475 |
| TCP 可达数 | 3000 |
| 真测通过数 | 500 |
| verified 输出数 | 86 |
| global 输出数 | 300 |
| all 输出数 | 28475 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 25.2 |
| fetch | 11.4 |
| generate | 15.2 |
| geo | 1.5 |
| probe | 107.2 |
| real_test | 91.1 |
| tcp | 73.4 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| hysteria2 | 12 | 10 | 2 | 83.3% |
| shadowsocks | 292 | 244 | 48 | 83.6% |
| socks | 1 | 0 | 1 | 0.0% |
| trojan | 17 | 16 | 1 | 94.1% |
| vless | 321 | 229 | 92 | 71.3% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 85 |
| 204:TimeoutError | 17 |
| 204:ProxyError | 13 |
| 204:ClientOSError | 9 |
| speed:TimeoutError | 6 |
| cn-block:ClientOSError | 4 |
| cn-block:TimeoutError | 2 |
| geo:TimeoutError | 2 |
| speed:ClientOSError | 2 |
| cn-block:ProxyError | 2 |
| geo:ProxyError | 1 |
| speed:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3927 |
| TimeoutError | 3662 |
| ConnectionRefusedError | 947 |
| OSError | 241 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.993 | prefer | 266 | 0.921 | 1879 |
| Surfboard-tg-mixed | 0.815 | prefer | 285 | 0.737 | 8250 |
| mheidari-all | 0.547 | observe | 88 | 0.466 | 15335 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ermaozi | 0.286 | observe | 3 | 0.667 | 445 |
| ermaozi-get_subscribe | 0.271 | observe | 1 | 1.0 | 399 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4848 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3993 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12158 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5220 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 8 |
| tg-V2RayRootFree | 0.175 | observe | 0 | None | 0 | 8 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.466 | 41 | 47 | 88 |
| ermaozi | 0.667 | 2 | 1 | 3 |
| Surfboard-tg-mixed | 0.737 | 210 | 75 | 285 |
| Au1rxx-base64 | 0.921 | 245 | 21 | 266 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15335 | yes | 6.41 | 0 |
| SoliSpirit-all | 12158 | yes | 6.77 | 0 |
| Surfboard-tg-mixed | 8250 | yes | 5.58 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.89 | 0 |
| barry-far-vless | 5330 | yes | 4.44 | 0 |
| Surfboard-tg-vless | 5220 | yes | 5.79 | 0 |
| 10ium-ScrapeCategorize-Vless | 4848 | yes | 4.22 | 0 |
| mahdibland-V2RayAggregator | 4500 | yes | 3.85 | 0 |
| MatinGhanbari-all-sub | 3993 | yes | 4.52 | 0 |
| Au1rxx-base64 | 1879 | yes | 2.43 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| socks | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 85 |
| 204 | 39 |
| speed | 9 |
| cn-block | 8 |
| geo | 3 |
