# AutoNodes 每日报告

生成时间：2026-12-06 07:54:06

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 2/85 |
| 原始节点数 | 78963 |
| 去重后节点数 | 28036 |
| TCP 可达数 | 3000 |
| 真测通过数 | 367 |
| verified 输出数 | 113 |
| global 输出数 | 300 |
| all 输出数 | 28036 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 32.1 |
| fetch | 6.9 |
| generate | 15.1 |
| geo | 1.5 |
| probe | 96.3 |
| real_test | 76.9 |
| tcp | 82.5 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 4 | 0 | 100.0% |
| http | 35 | 34 | 1 | 97.1% |
| hysteria2 | 16 | 14 | 2 | 87.5% |
| shadowsocks | 167 | 134 | 33 | 80.2% |
| socks | 5 | 5 | 0 | 100.0% |
| trojan | 13 | 11 | 2 | 84.6% |
| vless | 255 | 170 | 85 | 66.7% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 70 |
| geo:ClientOSError | 14 |
| 204:TimeoutError | 6 |
| 204:ProxyError | 6 |
| speed:ClientOSError | 6 |
| cn-block:ClientOSError | 5 |
| speed:TimeoutError | 4 |
| 204:ClientOSError | 3 |
| geo:ProxyError | 3 |
| cn-block:ProxyError | 2 |
| cn-block:TimeoutError | 1 |
| speed:ClientPayloadError | 1 |
| geo:status | 1 |
| speed:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6855 |
| ConnectionRefusedError | 1014 |
| OSError | 238 |
| gaierror | 208 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.971 | prefer | 39 | 0.974 | 501 |
| Au1rxx-base64 | 0.937 | prefer | 255 | 0.871 | 1729 |
| mheidari-all | 0.629 | observe | 191 | 0.55 | 14828 |
| ermaozi-get_subscribe | 0.375 | observe | 3 | 1.0 | 431 |
| tg-oneclickvpnkeys | 0.362 | observe | 3 | 1.0 | 93 |
| Surfboard-tg-vless | 0.287 | observe | 2 | 0.5 | 5438 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4657 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 11948 |
| Surfboard-tg-mixed | 0.255 | observe | 0 | None | 8311 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 12 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 4 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 489 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 484 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 367 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 345 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 344 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 336 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 314 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 309 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 233 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 220 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 2 | 2 |
| Surfboard-tg-vless | 0.5 | 1 | 1 | 2 |
| mheidari-all | 0.55 | 105 | 86 | 191 |
| Au1rxx-base64 | 0.871 | 222 | 33 | 255 |
| ermaozi | 0.974 | 38 | 1 | 39 |
| ermaozi-get_subscribe | 1.0 | 3 | 0 | 3 |
| tg-oneclickvpnkeys | 1.0 | 3 | 0 | 3 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14828 | yes | 4.96 | 0 |
| SoliSpirit-all | 11948 | yes | 2.13 | 0 |
| Surfboard-tg-mixed | 8311 | yes | 3.86 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 2.98 | 0 |
| barry-far-vless | 5652 | yes | 0.99 | 0 |
| Surfboard-tg-vless | 5438 | yes | 3.61 | 0 |
| 10ium-ScrapeCategorize-Vless | 4657 | yes | 1.21 | 0 |
| mahdibland-V2RayAggregator | 4449 | yes | 0.44 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 0.79 | 0 |
| ninja-vless | 1791 | yes | 3.3 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 70 |
| geo | 18 |
| 204 | 15 |
| speed | 12 |
| cn-block | 8 |
