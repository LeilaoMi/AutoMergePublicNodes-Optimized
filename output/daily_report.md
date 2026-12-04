# AutoNodes 每日报告

生成时间：2026-12-04 21:04:52

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 19/0 |
| 清理建议：优先/观察 | 4/84 |
| 原始节点数 | 78295 |
| 去重后节点数 | 27885 |
| TCP 可达数 | 3000 |
| 真测通过数 | 423 |
| verified 输出数 | 54 |
| global 输出数 | 300 |
| all 输出数 | 27885 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 28.8 |
| fetch | 6.8 |
| generate | 15.2 |
| geo | 1.5 |
| probe | 97.5 |
| real_test | 79.0 |
| tcp | 80.5 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 2 | 2 | 50.0% |
| http | 18 | 18 | 0 | 100.0% |
| hysteria2 | 15 | 12 | 3 | 80.0% |
| shadowsocks | 309 | 243 | 66 | 78.6% |
| socks | 1 | 0 | 1 | 0.0% |
| trojan | 3 | 3 | 0 | 100.0% |
| vless | 184 | 145 | 39 | 78.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 75 |
| 204:ProxyError | 9 |
| speed:TimeoutError | 7 |
| cn-block:ClientOSError | 7 |
| 204:TimeoutError | 5 |
| cn-block:TimeoutError | 4 |
| speed:ClientOSError | 3 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6884 |
| ConnectionRefusedError | 976 |
| gaierror | 313 |
| OSError | 239 |
| SSRFBlocked | 5 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.914 | prefer | 227 | 0.846 | 1785 |
| ermaozi | 0.904 | prefer | 18 | 1.0 | 389 |
| Surfboard-tg-mixed | 0.832 | prefer | 200 | 0.755 | 8051 |
| mheidari-all | 0.779 | prefer | 81 | 0.704 | 14595 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 11978 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6752 |
| tg-proxy_mtm | 0.266 | observe | 1 | 1.0 | 283 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4685 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5477 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| DeltaKronecker-all | 0.025 | observe | 0 | None | 1 | 0 |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 6 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 486 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 481 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 364 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 342 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 341 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 333 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 311 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 306 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 230 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 217 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| ermaozi-get_subscribe | 0.5 | 2 | 2 | 4 |
| mheidari-all | 0.704 | 57 | 24 | 81 |
| Surfboard-tg-mixed | 0.755 | 151 | 49 | 200 |
| Au1rxx-base64 | 0.846 | 192 | 35 | 227 |
| tg-proxy_mtm | 1.0 | 1 | 0 | 1 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 18 | 0 | 18 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14595 | yes | 4.59 | 0 |
| SoliSpirit-all | 11978 | yes | 5.22 | 0 |
| Surfboard-tg-mixed | 8051 | yes | 3.78 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 2.38 | 0 |
| barry-far-vless | 5685 | yes | 1.03 | 0 |
| Surfboard-tg-vless | 5477 | yes | 3.51 | 0 |
| 10ium-ScrapeCategorize-Vless | 4685 | yes | 2.6 | 0 |
| mahdibland-V2RayAggregator | 4437 | yes | 3.15 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 1.12 | 0 |
| ninja-vless | 1791 | yes | 3.25 | 0 |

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
| test_one_timeout | 75 |
| 204 | 14 |
| cn-block | 11 |
| speed | 10 |
| geo | 1 |
