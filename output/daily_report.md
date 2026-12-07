# AutoNodes 每日报告

生成时间：2026-12-07 08:40:09

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 2/85 |
| 原始节点数 | 79606 |
| 去重后节点数 | 28454 |
| TCP 可达数 | 3000 |
| 真测通过数 | 336 |
| verified 输出数 | 86 |
| global 输出数 | 300 |
| all 输出数 | 28454 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 25.5 |
| fetch | 6.6 |
| generate | 15.5 |
| geo | 1.5 |
| probe | 96.7 |
| real_test | 78.5 |
| tcp | 81.3 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 6 | 6 | 0 | 100.0% |
| http | 32 | 32 | 0 | 100.0% |
| hysteria2 | 13 | 13 | 0 | 100.0% |
| shadowsocks | 169 | 136 | 33 | 80.5% |
| socks | 6 | 6 | 0 | 100.0% |
| trojan | 6 | 6 | 0 | 100.0% |
| vless | 260 | 143 | 117 | 55.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 104 |
| 204:TimeoutError | 11 |
| speed:ClientOSError | 10 |
| 204:ClientOSError | 5 |
| geo:ClientOSError | 5 |
| speed:TimeoutError | 4 |
| 204:ProxyError | 3 |
| cn-block:TimeoutError | 2 |
| cn-block:ClientOSError | 2 |
| geo:ProxyError | 2 |
| speed:ClientPayloadError | 1 |
| cn-block:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6904 |
| ConnectionRefusedError | 1016 |
| gaierror | 327 |
| OSError | 237 |
| SSRFBlocked | 5 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.993 | prefer | 36 | 1.0 | 475 |
| Au1rxx-base64 | 0.881 | prefer | 241 | 0.813 | 1747 |
| mheidari-all | 0.573 | observe | 205 | 0.493 | 15217 |
| ripaojiedian-freenode | 0.44 | observe | 5 | 1.0 | 16 |
| Surfboard-tg-mixed | 0.391 | observe | 2 | 1.0 | 8516 |
| tg-oneclickvpnkeys | 0.315 | observe | 2 | 1.0 | 103 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4731 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3997 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12176 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5418 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| tg-golestan_vpn | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 12 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 491 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 486 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 369 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 347 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 346 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 338 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 316 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 311 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 235 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 222 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.493 | 101 | 104 | 205 |
| Au1rxx-base64 | 0.813 | 196 | 45 | 241 |
| Surfboard-tg-mixed | 1.0 | 2 | 0 | 2 |
| tg-oneclickvpnkeys | 1.0 | 2 | 0 | 2 |
| ripaojiedian-freenode | 1.0 | 5 | 0 | 5 |
| ermaozi | 1.0 | 36 | 0 | 36 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15217 | yes | 6.06 | 0 |
| SoliSpirit-all | 12176 | yes | 4.27 | 0 |
| Surfboard-tg-mixed | 8516 | yes | 4.12 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 2.47 | 0 |
| barry-far-vless | 5629 | yes | 0.72 | 0 |
| Surfboard-tg-vless | 5418 | yes | 3.55 | 0 |
| 10ium-ScrapeCategorize-Vless | 4731 | yes | 1.32 | 0 |
| mahdibland-V2RayAggregator | 4473 | yes | 3.11 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 0.81 | 0 |
| ninja-vless | 1791 | yes | 3.3 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 104 |
| 204 | 19 |
| speed | 15 |
| geo | 7 |
| cn-block | 5 |
