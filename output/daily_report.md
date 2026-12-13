# AutoNodes 每日报告

生成时间：2026-12-13 22:02:06

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 80701 |
| 去重后节点数 | 28856 |
| TCP 可达数 | 3000 |
| 真测通过数 | 395 |
| verified 输出数 | 44 |
| global 输出数 | 300 |
| all 输出数 | 28856 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 33.2 |
| fetch | 6.6 |
| generate | 15.0 |
| geo | 1.7 |
| probe | 98.6 |
| real_test | 78.2 |
| tcp | 89.1 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 5 | 4 | 1 | 80.0% |
| http | 20 | 20 | 0 | 100.0% |
| hysteria2 | 17 | 15 | 2 | 88.2% |
| shadowsocks | 250 | 210 | 40 | 84.0% |
| socks | 5 | 5 | 0 | 100.0% |
| trojan | 15 | 14 | 1 | 93.3% |
| vless | 177 | 132 | 45 | 74.6% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 54 |
| speed:TimeoutError | 7 |
| 204:ProxyError | 6 |
| 204:TimeoutError | 5 |
| cn-block:ClientOSError | 5 |
| 204:ClientOSError | 4 |
| cn-block:TimeoutError | 3 |
| speed:ClientOSError | 3 |
| cn-block:ProxyError | 1 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 7476 |
| ConnectionRefusedError | 1042 |
| OSError | 232 |
| gaierror | 119 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.97 | prefer | 20 | 1.0 | 392 |
| Au1rxx-base64 | 0.907 | prefer | 259 | 0.842 | 1708 |
| Surfboard-tg-mixed | 0.873 | prefer | 182 | 0.797 | 8322 |
| mheidari-all | 0.541 | observe | 19 | 0.474 | 15673 |
| tg-LonUp_M | 0.365 | observe | 3 | 1.0 | 165 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6752 |
| tg-oneclickvpnkeys | 0.314 | observe | 2 | 1.0 | 73 |
| ermaozi-get_subscribe | 0.282 | observe | 3 | 0.667 | 335 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4818 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 10 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 6 |
| tg-freeiranianv2rey | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 501 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 496 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 379 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 357 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 356 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 348 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 326 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 321 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 245 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 232 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.474 | 9 | 10 | 19 |
| ermaozi-get_subscribe | 0.667 | 2 | 1 | 3 |
| Surfboard-tg-mixed | 0.797 | 145 | 37 | 182 |
| Au1rxx-base64 | 0.842 | 218 | 41 | 259 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| tg-oneclickvpnkeys | 1.0 | 2 | 0 | 2 |
| tg-LonUp_M | 1.0 | 3 | 0 | 3 |
| ermaozi | 1.0 | 20 | 0 | 20 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15673 | yes | 5.81 | 0 |
| SoliSpirit-all | 12899 | yes | 3.46 | 0 |
| Surfboard-tg-mixed | 8322 | yes | 5.24 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.68 | 0 |
| barry-far-vless | 5600 | yes | 2.94 | 0 |
| Surfboard-tg-vless | 5388 | yes | 4.93 | 0 |
| 10ium-ScrapeCategorize-Vless | 4818 | yes | 0.57 | 0 |
| mahdibland-V2RayAggregator | 4517 | yes | 3.17 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 0.37 | 0 |
| ninja-vless | 1791 | yes | 3.26 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 54 |
| 204 | 15 |
| speed | 10 |
| cn-block | 9 |
| geo | 1 |
