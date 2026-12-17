# AutoNodes 每日报告

生成时间：2026-12-17 13:27:20

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 79989 |
| 去重后节点数 | 28386 |
| TCP 可达数 | 3000 |
| 真测通过数 | 639 |
| verified 输出数 | 53 |
| global 输出数 | 300 |
| all 输出数 | 28386 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 28.6 |
| fetch | 11.4 |
| generate | 15.0 |
| geo | 1.7 |
| probe | 108.8 |
| real_test | 72.4 |
| tcp | 60.9 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 13 | 12 | 1 | 92.3% |
| shadowsocks | 481 | 454 | 27 | 94.4% |
| socks | 1 | 0 | 1 | 0.0% |
| trojan | 18 | 16 | 2 | 88.9% |
| vless | 197 | 157 | 40 | 79.7% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 35 |
| 204:ProxyError | 11 |
| 204:TimeoutError | 9 |
| speed:TimeoutError | 7 |
| cn-block:TimeoutError | 3 |
| cn-block:ClientOSError | 2 |
| geo:ProxyError | 1 |
| speed:ClientOSError | 1 |
| geo:TimeoutError | 1 |
| cn-block:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4435 |
| TimeoutError | 3466 |
| ConnectionRefusedError | 898 |
| OSError | 243 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 410 | 0.951 | 1940 |
| mheidari-all | 0.912 | prefer | 283 | 0.834 | 15346 |
| Surfboard-tg-mixed | 0.72 | prefer | 15 | 0.8 | 8333 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6732 |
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
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| Surfboard-tg-mixed | 0.8 | 12 | 3 | 15 |
| mheidari-all | 0.834 | 236 | 47 | 283 |
| Au1rxx-base64 | 0.951 | 390 | 20 | 410 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15346 | yes | 6.74 | 0 |
| SoliSpirit-all | 12615 | yes | 7.12 | 0 |
| Surfboard-tg-mixed | 8333 | yes | 5.89 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 4.87 | 0 |
| barry-far-vless | 5307 | yes | 4.31 | 0 |
| Surfboard-tg-vless | 5152 | yes | 6.11 | 0 |
| 10ium-ScrapeCategorize-Vless | 4675 | yes | 5.46 | 0 |
| mahdibland-V2RayAggregator | 4595 | yes | 4.08 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 5.6 | 0 |
| Au1rxx-base64 | 1940 | yes | 3.37 | 0 |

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
| test_one_timeout | 35 |
| 204 | 20 |
| speed | 8 |
| cn-block | 6 |
| geo | 2 |
