# AutoNodes 每日报告

生成时间：2026-12-12 15:34:42

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 2/85 |
| 原始节点数 | 79119 |
| 去重后节点数 | 28348 |
| TCP 可达数 | 3000 |
| 真测通过数 | 173 |
| verified 输出数 | 35 |
| global 输出数 | 174 |
| all 输出数 | 28348 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 21.5 |
| fetch | 5.3 |
| generate | 11.4 |
| geo | 1.4 |
| probe | 78.9 |
| real_test | 59.5 |
| tcp | 85.7 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 4 | 0 | 100.0% |
| http | 17 | 17 | 0 | 100.0% |
| hysteria2 | 19 | 15 | 4 | 78.9% |
| shadowsocks | 82 | 62 | 20 | 75.6% |
| trojan | 9 | 6 | 3 | 66.7% |
| vless | 123 | 69 | 54 | 56.1% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 46 |
| speed:TimeoutError | 11 |
| 204:TimeoutError | 10 |
| cn-block:ClientOSError | 3 |
| 204:ProxyError | 3 |
| 204:ClientOSError | 3 |
| geo:ClientOSError | 2 |
| cn-block:ProxyError | 2 |
| speed:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 7140 |
| ConnectionRefusedError | 1047 |
| OSError | 234 |
| gaierror | 202 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.887 | prefer | 113 | 0.823 | 1748 |
| zhangkai | 0.856 | prefer | 17 | 1.0 | 27 |
| Surfboard-tg-mixed | 0.671 | observe | 20 | 0.6 | 8258 |
| mheidari-all | 0.551 | observe | 100 | 0.47 | 14632 |
| ermaozi-get_subscribe | 0.372 | observe | 3 | 1.0 | 341 |
| tg-LonUp_M | 0.261 | observe | 1 | 1.0 | 161 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4969 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12677 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5317 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 5 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-PrivateVPNs | 0.175 | observe | 0 | None | 0 | 12 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 499 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 494 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 377 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 355 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 354 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 346 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 324 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 319 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 243 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 230 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.47 | 47 | 53 | 100 |
| Surfboard-tg-mixed | 0.6 | 12 | 8 | 20 |
| Au1rxx-base64 | 0.823 | 93 | 20 | 113 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 3 | 0 | 3 |
| zhangkai | 1.0 | 17 | 0 | 17 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14632 | yes | 4.5 | 0 |
| SoliSpirit-all | 12677 | yes | 0.62 | 0 |
| Surfboard-tg-mixed | 8258 | yes | 3.49 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.67 | 0 |
| barry-far-vless | 5538 | yes | 0.92 | 0 |
| Surfboard-tg-vless | 5317 | yes | 3.14 | 0 |
| 10ium-ScrapeCategorize-Vless | 4969 | yes | 0.76 | 0 |
| mahdibland-V2RayAggregator | 4470 | yes | 2.43 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 1.73 | 0 |
| ninja-vless | 1791 | yes | 2.51 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 46 |
| 204 | 16 |
| speed | 12 |
| cn-block | 5 |
| geo | 2 |
