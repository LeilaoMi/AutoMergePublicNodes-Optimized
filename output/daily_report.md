# AutoNodes 每日报告

生成时间：2026-12-06 20:47:59

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 2/85 |
| 原始节点数 | 79348 |
| 去重后节点数 | 28231 |
| TCP 可达数 | 3000 |
| 真测通过数 | 327 |
| verified 输出数 | 68 |
| global 输出数 | 300 |
| all 输出数 | 28231 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 41.0 |
| fetch | 5.0 |
| generate | 12.1 |
| geo | 1.5 |
| probe | 83.5 |
| real_test | 81.5 |
| tcp | 80.2 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 3 | 1 | 75.0% |
| http | 26 | 25 | 1 | 96.2% |
| hysteria2 | 21 | 20 | 1 | 95.2% |
| shadowsocks | 157 | 116 | 41 | 73.9% |
| trojan | 7 | 5 | 2 | 71.4% |
| vless | 254 | 158 | 96 | 62.2% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 117 |
| 204:ProxyError | 6 |
| cn-block:ClientOSError | 5 |
| speed:ClientOSError | 5 |
| geo:TimeoutError | 3 |
| 204:TimeoutError | 2 |
| speed:status | 1 |
| cn-block:TimeoutError | 1 |
| geo:ClientOSError | 1 |
| cn-block:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6853 |
| ConnectionRefusedError | 1017 |
| gaierror | 312 |
| OSError | 237 |
| SSRFBlocked | 5 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.981 | prefer | 25 | 1.0 | 441 |
| Au1rxx-base64 | 0.806 | prefer | 284 | 0.736 | 1783 |
| mheidari-all | 0.646 | observe | 150 | 0.567 | 14917 |
| Surfboard-tg-mixed | 0.519 | observe | 5 | 1.0 | 8516 |
| ermaozi-get_subscribe | 0.284 | observe | 3 | 0.667 | 379 |
| tg-oneclickvpnkeys | 0.258 | observe | 1 | 1.0 | 74 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4731 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3997 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12272 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5418 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| tg-golestan_vpn | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 10 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 490 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 485 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 368 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 346 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 345 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 337 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 315 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 310 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 234 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 221 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mahdibland-V2RayAggregator | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.567 | 85 | 65 | 150 |
| ermaozi-get_subscribe | 0.667 | 2 | 1 | 3 |
| Au1rxx-base64 | 0.736 | 209 | 75 | 284 |
| tg-oneclickvpnkeys | 1.0 | 1 | 0 | 1 |
| Surfboard-tg-mixed | 1.0 | 5 | 0 | 5 |
| ermaozi | 1.0 | 25 | 0 | 25 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14917 | yes | 4.43 | 0 |
| SoliSpirit-all | 12272 | yes | 1.21 | 0 |
| Surfboard-tg-mixed | 8516 | yes | 2.53 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.76 | 0 |
| barry-far-vless | 5546 | yes | 0.81 | 0 |
| Surfboard-tg-vless | 5418 | yes | 2.66 | 0 |
| 10ium-ScrapeCategorize-Vless | 4731 | yes | 0.64 | 0 |
| mahdibland-V2RayAggregator | 4449 | yes | 0.29 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 0.88 | 0 |
| ninja-vless | 1791 | yes | 2.31 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 117 |
| 204 | 8 |
| cn-block | 7 |
| speed | 6 |
| geo | 4 |
