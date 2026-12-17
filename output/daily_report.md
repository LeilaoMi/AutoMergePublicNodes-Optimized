# AutoNodes 每日报告

生成时间：2026-12-17 13:34:05

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 80021 |
| 去重后节点数 | 28390 |
| TCP 可达数 | 3000 |
| 真测通过数 | 660 |
| verified 输出数 | 70 |
| global 输出数 | 300 |
| all 输出数 | 28390 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 22.8 |
| fetch | 9.6 |
| generate | 11.6 |
| geo | 1.5 |
| probe | 88.8 |
| real_test | 86.8 |
| tcp | 60.7 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 16 | 15 | 1 | 93.8% |
| shadowsocks | 500 | 480 | 20 | 96.0% |
| trojan | 17 | 16 | 1 | 94.1% |
| vless | 214 | 149 | 65 | 69.6% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 53 |
| cn-block:TimeoutError | 7 |
| 204:TimeoutError | 6 |
| speed:TimeoutError | 5 |
| cn-block:ClientOSError | 5 |
| 204:ProxyError | 5 |
| 204:ClientOSError | 3 |
| geo:TimeoutError | 1 |
| speed:ClientOSError | 1 |
| cn-block:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4734 |
| TimeoutError | 3449 |
| ConnectionRefusedError | 909 |
| OSError | 239 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 428 | 0.963 | 1956 |
| Surfboard-tg-mixed | 0.955 | prefer | 30 | 0.9 | 8333 |
| mheidari-all | 0.842 | prefer | 288 | 0.764 | 15346 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4675 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12615 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5152 |
| barry-far-vless | 0.255 | observe | 0 | None | 5307 |
| mahdibland-V2RayAggregator | 0.255 | observe | 0 | None | 4595 |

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
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 12 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.764 | 220 | 68 | 288 |
| Surfboard-tg-mixed | 0.9 | 27 | 3 | 30 |
| Au1rxx-base64 | 0.963 | 412 | 16 | 428 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15346 | yes | 5.11 | 0 |
| SoliSpirit-all | 12615 | yes | 4.06 | 0 |
| Surfboard-tg-mixed | 8333 | yes | 3.65 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.38 | 0 |
| barry-far-vless | 5307 | yes | 3.26 | 0 |
| Surfboard-tg-vless | 5152 | yes | 3.79 | 0 |
| 10ium-ScrapeCategorize-Vless | 4675 | yes | 3.11 | 0 |
| mahdibland-V2RayAggregator | 4595 | yes | 2.89 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 3.4 | 0 |
| Au1rxx-base64 | 1956 | yes | 2.83 | 0 |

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
| test_one_timeout | 53 |
| 204 | 14 |
| cn-block | 13 |
| speed | 6 |
| geo | 1 |
