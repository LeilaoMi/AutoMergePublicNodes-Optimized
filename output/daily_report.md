# AutoNodes 每日报告

生成时间：2026-12-08 02:23:32

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 1/86 |
| 原始节点数 | 79120 |
| 去重后节点数 | 28396 |
| TCP 可达数 | 3000 |
| 真测通过数 | 439 |
| verified 输出数 | 54 |
| global 输出数 | 300 |
| all 输出数 | 28396 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 32.2 |
| fetch | 6.6 |
| generate | 15.1 |
| geo | 1.5 |
| probe | 97.2 |
| real_test | 78.3 |
| tcp | 80.1 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| http | 35 | 17 | 18 | 48.6% |
| hysteria2 | 16 | 16 | 0 | 100.0% |
| shadowsocks | 214 | 171 | 43 | 79.9% |
| socks | 4 | 3 | 1 | 75.0% |
| trojan | 13 | 9 | 4 | 69.2% |
| vless | 411 | 225 | 186 | 54.7% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 98 |
| speed:ClientOSError | 77 |
| speed:status | 43 |
| geo:ClientOSError | 14 |
| cn-block:ClientOSError | 6 |
| 204:ProxyError | 5 |
| geo:ProxyError | 3 |
| speed:TimeoutError | 2 |
| 204:TimeoutError | 1 |
| 204:ClientOSError | 1 |
| 204:ServerDisconnectedError | 1 |
| cn-block:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6682 |
| ConnectionRefusedError | 1050 |
| gaierror | 309 |
| OSError | 239 |
| SSRFBlocked | 5 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.909 | prefer | 249 | 0.843 | 1716 |
| mheidari-all | 0.6 | observe | 396 | 0.52 | 15198 |
| ermaozi | 0.554 | observe | 39 | 0.538 | 446 |
| Surfboard-tg-mixed | 0.373 | observe | 5 | 0.6 | 8395 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 12161 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4750 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5364 |
| barry-far-vless | 0.255 | observe | 0 | None | 5572 |
| mahdibland-V2RayAggregator | 0.255 | observe | 0 | None | 4473 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| tg-golestan_vpn | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 11 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 492 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 487 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 370 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 348 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 347 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 339 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 317 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 312 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 236 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 223 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 1 | 1 |
| ripaojiedian-freenode | 0.333 | 1 | 2 | 3 |
| mheidari-all | 0.52 | 206 | 190 | 396 |
| ermaozi | 0.538 | 21 | 18 | 39 |
| Surfboard-tg-mixed | 0.6 | 3 | 2 | 5 |
| Au1rxx-base64 | 0.843 | 210 | 39 | 249 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15198 | yes | 5.87 | 0 |
| SoliSpirit-all | 12161 | yes | 4.18 | 0 |
| Surfboard-tg-mixed | 8395 | yes | 4.94 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 3.54 | 0 |
| barry-far-vless | 5572 | yes | 2.38 | 0 |
| Surfboard-tg-vless | 5364 | yes | 3.31 | 0 |
| 10ium-ScrapeCategorize-Vless | 4750 | yes | 2.73 | 0 |
| mahdibland-V2RayAggregator | 4473 | yes | 3.62 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 2.82 | 0 |
| ninja-vless | 1791 | yes | 3.07 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 122 |
| test_one_timeout | 98 |
| geo | 17 |
| 204 | 8 |
| cn-block | 7 |
