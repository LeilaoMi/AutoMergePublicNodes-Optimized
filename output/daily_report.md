# AutoNodes 每日报告

生成时间：2026-11-29 20:46:54

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 19/0 |
| 清理建议：优先/观察 | 3/85 |
| 原始节点数 | 78094 |
| 去重后节点数 | 27068 |
| TCP 可达数 | 3000 |
| 真测通过数 | 343 |
| verified 输出数 | 35 |
| global 输出数 | 300 |
| all 输出数 | 27068 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 24.6 |
| fetch | 6.6 |
| generate | 14.4 |
| geo | 1.6 |
| probe | 92.1 |
| real_test | 81.1 |
| tcp | 81.7 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 27 | 27 | 0 | 100.0% |
| hysteria2 | 13 | 11 | 2 | 84.6% |
| shadowsocks | 287 | 210 | 77 | 73.2% |
| socks | 6 | 5 | 1 | 83.3% |
| vless | 176 | 95 | 81 | 54.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 107 |
| speed:ClientOSError | 23 |
| speed:TimeoutError | 8 |
| cn-block:ClientOSError | 6 |
| 204:TimeoutError | 5 |
| 204:ProxyError | 4 |
| cn-block:ProxyError | 3 |
| cn-block:TimeoutError | 3 |
| 204:ClientOSError | 1 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6855 |
| ConnectionRefusedError | 960 |
| OSError | 237 |
| gaierror | 169 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.986 | prefer | 30 | 1.0 | 442 |
| Au1rxx-base64 | 0.848 | prefer | 115 | 0.783 | 1751 |
| mheidari-all | 0.741 | prefer | 116 | 0.664 | 14300 |
| Surfboard-tg-mixed | 0.682 | observe | 244 | 0.602 | 8271 |
| MatinGhanbari-all-sub | 0.391 | observe | 2 | 1.0 | 3997 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6752 |
| ninja-vless | 0.327 | observe | 1 | 1.0 | 1791 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4864 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 11937 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5416 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| DeltaKronecker-all | 0.025 | observe | 0 | None | 1 | 0 |
| tg-VmessProtocol | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 480 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 475 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 358 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 336 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 335 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 327 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 305 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 300 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 224 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 211 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.602 | 147 | 97 | 244 |
| mheidari-all | 0.664 | 77 | 39 | 116 |
| Au1rxx-base64 | 0.783 | 90 | 25 | 115 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |
| MatinGhanbari-all-sub | 1.0 | 2 | 0 | 2 |
| ermaozi | 1.0 | 30 | 0 | 30 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14300 | yes | 5.83 | 0 |
| SoliSpirit-all | 11937 | yes | 4.24 | 0 |
| Surfboard-tg-mixed | 8271 | yes | 3.64 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 2.47 | 0 |
| barry-far-vless | 5597 | yes | 1.29 | 0 |
| Surfboard-tg-vless | 5416 | yes | 3.38 | 0 |
| 10ium-ScrapeCategorize-Vless | 4864 | yes | 1.09 | 0 |
| mahdibland-V2RayAggregator | 4407 | yes | 3.0 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 0.81 | 0 |
| ninja-vless | 1791 | yes | 3.17 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 107 |
| speed | 31 |
| cn-block | 12 |
| 204 | 10 |
| geo | 1 |
