# AutoNodes 每日报告

生成时间：2026-12-14 14:36:16

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 80204 |
| 去重后节点数 | 28555 |
| TCP 可达数 | 3000 |
| 真测通过数 | 426 |
| verified 输出数 | 59 |
| global 输出数 | 300 |
| all 输出数 | 28555 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 24.4 |
| fetch | 7.6 |
| generate | 15.9 |
| geo | 1.5 |
| probe | 101.1 |
| real_test | 80.7 |
| tcp | 85.0 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 5 | 4 | 1 | 80.0% |
| http | 20 | 20 | 0 | 100.0% |
| hysteria2 | 16 | 14 | 2 | 87.5% |
| shadowsocks | 256 | 204 | 52 | 79.7% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 19 | 18 | 1 | 94.7% |
| vless | 232 | 166 | 66 | 71.6% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 69 |
| 204:TimeoutError | 16 |
| 204:ProxyError | 9 |
| cn-block:ClientOSError | 6 |
| cn-block:TimeoutError | 5 |
| speed:TimeoutError | 5 |
| speed:ClientOSError | 4 |
| 204:ClientOSError | 4 |
| geo:TimeoutError | 3 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 7121 |
| ConnectionRefusedError | 1066 |
| gaierror | 245 |
| OSError | 238 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.972 | prefer | 21 | 1.0 | 378 |
| Au1rxx-base64 | 0.905 | prefer | 293 | 0.84 | 1705 |
| Surfboard-tg-mixed | 0.774 | prefer | 194 | 0.696 | 8265 |
| mheidari-all | 0.648 | observe | 35 | 0.571 | 15058 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 13184 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6752 |
| ermaozi-get_subscribe | 0.281 | observe | 3 | 0.667 | 323 |
| tg-LonUp_M | 0.262 | observe | 1 | 1.0 | 165 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4818 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-PrivateVPNs | 0.175 | observe | 0 | None | 0 | 12 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 502 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 497 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 380 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 358 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 357 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 349 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 327 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 322 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 246 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 233 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.571 | 20 | 15 | 35 |
| ermaozi-get_subscribe | 0.667 | 2 | 1 | 3 |
| Surfboard-tg-mixed | 0.696 | 135 | 59 | 194 |
| Au1rxx-base64 | 0.84 | 246 | 47 | 293 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 21 | 0 | 21 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15058 | yes | 5.63 | 0 |
| SoliSpirit-all | 13184 | yes | 2.8 | 0 |
| Surfboard-tg-mixed | 8265 | yes | 4.77 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 3.07 | 0 |
| barry-far-vless | 5521 | yes | 1.16 | 0 |
| Surfboard-tg-vless | 5328 | yes | 3.88 | 0 |
| 10ium-ScrapeCategorize-Vless | 4818 | yes | 1.75 | 0 |
| mahdibland-V2RayAggregator | 4517 | yes | 3.46 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 1.47 | 0 |
| ninja-vless | 1791 | yes | 3.6 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 69 |
| 204 | 29 |
| cn-block | 11 |
| speed | 9 |
| geo | 4 |
