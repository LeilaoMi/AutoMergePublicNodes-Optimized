# AutoNodes 每日报告

生成时间：2026-12-04 08:08:02

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 84/107 |
| 清理建议：禁用/降权 | 19/0 |
| 清理建议：优先/观察 | 3/85 |
| 原始节点数 | 78085 |
| 去重后节点数 | 27910 |
| TCP 可达数 | 3000 |
| 真测通过数 | 406 |
| verified 输出数 | 41 |
| global 输出数 | 300 |
| all 输出数 | 27910 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 24.1 |
| fetch | 6.3 |
| generate | 14.9 |
| geo | 1.2 |
| probe | 101.4 |
| real_test | 80.6 |
| tcp | 81.2 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 40 | 37 | 3 | 92.5% |
| hysteria2 | 8 | 8 | 0 | 100.0% |
| shadowsocks | 274 | 218 | 56 | 79.6% |
| socks | 5 | 4 | 1 | 80.0% |
| trojan | 5 | 4 | 1 | 80.0% |
| vless | 211 | 139 | 72 | 65.9% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 96 |
| 204:TimeoutError | 7 |
| speed:ClientOSError | 6 |
| 204:ClientOSError | 5 |
| cn-block:ClientOSError | 5 |
| cn-block:ProxyError | 4 |
| speed:TimeoutError | 3 |
| 204:ProxyError | 2 |
| geo:ProxyError | 2 |
| cn-block:TimeoutError | 2 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6934 |
| ConnectionRefusedError | 1167 |
| gaierror | 284 |
| OSError | 239 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.936 | prefer | 247 | 0.87 | 1705 |
| ermaozi | 0.931 | prefer | 44 | 0.932 | 460 |
| Surfboard-tg-mixed | 0.759 | prefer | 157 | 0.682 | 8051 |
| mheidari-all | 0.564 | observe | 91 | 0.484 | 14788 |
| roosterkid-openproxylist-v2ray | 0.315 | observe | 2 | 1.0 | 105 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6752 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4685 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 11986 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5477 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| DeltaKronecker-all | 0.025 | observe | 0 | None | 1 | 0 |
| chromego_merge | 0.025 | observe | 0 | None | 1 | 0 |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| tg-VmessProtocol | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 10 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 485 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 480 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 363 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 341 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 340 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 332 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 310 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 305 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 229 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 216 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.484 | 44 | 47 | 91 |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| Surfboard-tg-mixed | 0.682 | 107 | 50 | 157 |
| Au1rxx-base64 | 0.87 | 215 | 32 | 247 |
| ermaozi | 0.932 | 41 | 3 | 44 |
| roosterkid-openproxylist-v2ray | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14788 | yes | 5.75 | 0 |
| SoliSpirit-all | 11986 | yes | 4.59 | 0 |
| Surfboard-tg-mixed | 8051 | yes | 3.32 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.9 | 0 |
| barry-far-vless | 5695 | yes | 2.47 | 0 |
| Surfboard-tg-vless | 5477 | yes | 3.54 | 0 |
| 10ium-ScrapeCategorize-Vless | 4685 | yes | 3.97 | 0 |
| mahdibland-V2RayAggregator | 4457 | yes | 3.05 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 3.75 | 0 |
| ninja-vless | 1791 | yes | 2.96 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 96 |
| 204 | 14 |
| cn-block | 11 |
| speed | 9 |
| geo | 3 |
