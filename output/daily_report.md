# AutoNodes 每日报告

生成时间：2026-12-09 11:46:06

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 78873 |
| 去重后节点数 | 28415 |
| TCP 可达数 | 3000 |
| 真测通过数 | 365 |
| verified 输出数 | 60 |
| global 输出数 | 300 |
| all 输出数 | 28415 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 33.5 |
| fetch | 5.1 |
| generate | 9.6 |
| geo | 1.4 |
| probe | 71.4 |
| real_test | 87.9 |
| tcp | 76.1 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 12 | 9 | 3 | 75.0% |
| http | 37 | 36 | 1 | 97.3% |
| hysteria2 | 18 | 17 | 1 | 94.4% |
| shadowsocks | 179 | 135 | 44 | 75.4% |
| socks | 9 | 8 | 1 | 88.9% |
| trojan | 3 | 3 | 0 | 100.0% |
| vless | 247 | 166 | 81 | 67.2% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 87 |
| 204:ProxyError | 14 |
| cn-block:ClientOSError | 9 |
| speed:TimeoutError | 5 |
| 204:TimeoutError | 4 |
| speed:ClientOSError | 4 |
| cn-block:TimeoutError | 4 |
| cn-block:ProxyError | 2 |
| 204:ClientOSError | 1 |
| geo:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6298 |
| ConnectionRefusedError | 1045 |
| gaierror | 516 |
| OSError | 375 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.967 | prefer | 38 | 0.974 | 429 |
| Au1rxx-base64 | 0.92 | prefer | 261 | 0.851 | 1810 |
| Surfboard-tg-mixed | 0.749 | prefer | 13 | 0.923 | 8175 |
| mheidari-all | 0.607 | observe | 186 | 0.527 | 15103 |
| tg-oneclickvpnkeys | 0.316 | observe | 2 | 1.0 | 114 |
| tg-LonUp_M | 0.275 | observe | 3 | 0.667 | 167 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4804 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3997 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12085 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5317 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 9 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 4 |
| tg-VmessProtocol | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 494 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 489 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 372 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 350 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 349 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 341 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 319 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 314 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 238 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 225 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.5 | 1 | 1 | 2 |
| mheidari-all | 0.527 | 98 | 88 | 186 |
| tg-LonUp_M | 0.667 | 2 | 1 | 3 |
| Au1rxx-base64 | 0.851 | 222 | 39 | 261 |
| Surfboard-tg-mixed | 0.923 | 12 | 1 | 13 |
| ermaozi | 0.974 | 37 | 1 | 38 |
| tg-oneclickvpnkeys | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15103 | yes | 4.07 | 0 |
| SoliSpirit-all | 12085 | yes | 1.58 | 0 |
| Surfboard-tg-mixed | 8175 | yes | 2.62 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 0.99 | 0 |
| barry-far-vless | 5531 | yes | 1.2 | 0 |
| Surfboard-tg-vless | 5317 | yes | 2.44 | 0 |
| 10ium-ScrapeCategorize-Vless | 4804 | yes | 1.35 | 0 |
| mahdibland-V2RayAggregator | 4427 | yes | 2.19 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 1.04 | 0 |
| Au1rxx-base64 | 1810 | yes | 1.24 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 87 |
| 204 | 19 |
| cn-block | 15 |
| speed | 9 |
| geo | 1 |
