# AutoNodes 每日报告

生成时间：2026-12-08 18:51:46

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 2/85 |
| 原始节点数 | 79163 |
| 去重后节点数 | 28482 |
| TCP 可达数 | 3000 |
| 真测通过数 | 259 |
| verified 输出数 | 43 |
| global 输出数 | 263 |
| all 输出数 | 28482 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 36.7 |
| fetch | 4.7 |
| generate | 9.3 |
| geo | 1.4 |
| probe | 69.1 |
| real_test | 67.3 |
| tcp | 74.4 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 5 | 4 | 1 | 80.0% |
| http | 18 | 18 | 0 | 100.0% |
| hysteria2 | 17 | 16 | 1 | 94.1% |
| shadowsocks | 135 | 101 | 34 | 74.8% |
| socks | 6 | 5 | 1 | 83.3% |
| trojan | 5 | 1 | 4 | 20.0% |
| vless | 174 | 120 | 54 | 69.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 67 |
| 204:TimeoutError | 7 |
| 204:ProxyError | 5 |
| speed:TimeoutError | 4 |
| cn-block:ProxyError | 4 |
| cn-block:TimeoutError | 3 |
| 204:ClientOSError | 2 |
| geo:ClientOSError | 2 |
| cn-block:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6135 |
| ConnectionRefusedError | 1092 |
| gaierror | 496 |
| OSError | 389 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.923 | prefer | 210 | 0.857 | 1739 |
| ermaozi | 0.837 | prefer | 16 | 1.0 | 384 |
| mheidari-all | 0.551 | observe | 119 | 0.471 | 15261 |
| tg-LonUp_M | 0.446 | observe | 5 | 1.0 | 172 |
| tg-oneclickvpnkeys | 0.404 | observe | 4 | 1.0 | 106 |
| Surfboard-tg-mixed | 0.4 | observe | 4 | 0.75 | 8334 |
| ermaozi-get_subscribe | 0.269 | observe | 1 | 1.0 | 347 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4804 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12253 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 10 |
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
| disable | tg-Letiranbreath | 0.0 | 0 | None | 493 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 488 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 371 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 349 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 348 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 340 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 318 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 313 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 237 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 224 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mahdibland-V2RayAggregator | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.471 | 56 | 63 | 119 |
| Surfboard-tg-mixed | 0.75 | 3 | 1 | 4 |
| Au1rxx-base64 | 0.857 | 180 | 30 | 210 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| tg-oneclickvpnkeys | 1.0 | 4 | 0 | 4 |
| tg-LonUp_M | 1.0 | 5 | 0 | 5 |
| ermaozi | 1.0 | 16 | 0 | 16 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15261 | yes | 3.49 | 0 |
| SoliSpirit-all | 12253 | yes | 1.1 | 0 |
| Surfboard-tg-mixed | 8334 | yes | 2.68 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.95 | 0 |
| barry-far-vless | 5458 | yes | 0.84 | 0 |
| Surfboard-tg-vless | 5244 | yes | 2.52 | 0 |
| 10ium-ScrapeCategorize-Vless | 4804 | yes | 0.35 | 0 |
| mahdibland-V2RayAggregator | 4516 | yes | 2.11 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 0.7 | 0 |
| ninja-vless | 1791 | yes | 2.16 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 67 |
| 204 | 14 |
| cn-block | 8 |
| speed | 4 |
| geo | 2 |
