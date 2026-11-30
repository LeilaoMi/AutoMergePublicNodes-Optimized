# AutoNodes 每日报告

生成时间：2026-11-30 08:47:42

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 19/0 |
| 清理建议：优先/观察 | 4/84 |
| 原始节点数 | 77932 |
| 去重后节点数 | 27002 |
| TCP 可达数 | 3000 |
| 真测通过数 | 408 |
| verified 输出数 | 78 |
| global 输出数 | 300 |
| all 输出数 | 27002 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 29.9 |
| fetch | 4.9 |
| generate | 10.7 |
| geo | 1.4 |
| probe | 90.1 |
| real_test | 82.3 |
| tcp | 81.8 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| http | 27 | 27 | 0 | 100.0% |
| hysteria2 | 10 | 9 | 1 | 90.0% |
| shadowsocks | 264 | 212 | 52 | 80.3% |
| socks | 6 | 5 | 1 | 83.3% |
| trojan | 1 | 1 | 0 | 100.0% |
| vless | 266 | 158 | 108 | 59.4% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 115 |
| 204:ProxyError | 9 |
| 204:TimeoutError | 9 |
| speed:ClientOSError | 9 |
| 204:ClientOSError | 6 |
| cn-block:TimeoutError | 4 |
| speed:TimeoutError | 4 |
| geo:ClientOSError | 3 |
| geo:ProxyError | 2 |
| speed:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6937 |
| ConnectionRefusedError | 948 |
| OSError | 238 |
| gaierror | 158 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.985 | prefer | 29 | 1.0 | 427 |
| Surfboard-tg-mixed | 0.863 | prefer | 141 | 0.787 | 8271 |
| Au1rxx-base64 | 0.771 | prefer | 145 | 0.703 | 1751 |
| mheidari-all | 0.733 | prefer | 257 | 0.654 | 14114 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6752 |
| ermaozi-get_subscribe | 0.27 | observe | 1 | 1.0 | 372 |
| tg-LonUp_M | 0.262 | observe | 1 | 1.0 | 169 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4864 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3997 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 11872 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| DeltaKronecker-all | 0.025 | observe | 0 | None | 1 | 0 |
| tg-VmessProtocol | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 11 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 481 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 476 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 359 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 337 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 336 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 328 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 306 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 301 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 225 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 212 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.654 | 168 | 89 | 257 |
| Au1rxx-base64 | 0.703 | 102 | 43 | 145 |
| Surfboard-tg-mixed | 0.787 | 111 | 30 | 141 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 29 | 0 | 29 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14114 | yes | 4.09 | 0 |
| SoliSpirit-all | 11872 | yes | 2.71 | 0 |
| Surfboard-tg-mixed | 8271 | yes | 3.78 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 2.26 | 0 |
| barry-far-vless | 5597 | yes | 1.54 | 0 |
| Surfboard-tg-vless | 5416 | yes | 3.3 | 0 |
| 10ium-ScrapeCategorize-Vless | 4864 | yes | 1.7 | 0 |
| mahdibland-V2RayAggregator | 4457 | yes | 0.15 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 2.32 | 0 |
| ninja-vless | 1791 | yes | 2.18 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 115 |
| 204 | 24 |
| speed | 14 |
| geo | 5 |
| cn-block | 4 |
