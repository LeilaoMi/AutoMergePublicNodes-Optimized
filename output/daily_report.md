# AutoNodes 每日报告

生成时间：2026-12-03 07:54:09

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/107 |
| 清理建议：禁用/降权 | 19/0 |
| 清理建议：优先/观察 | 3/85 |
| 原始节点数 | 78528 |
| 去重后节点数 | 28025 |
| TCP 可达数 | 3000 |
| 真测通过数 | 496 |
| verified 输出数 | 30 |
| global 输出数 | 300 |
| all 输出数 | 28025 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 23.2 |
| fetch | 4.8 |
| generate | 11.9 |
| geo | 1.4 |
| probe | 82.6 |
| real_test | 85.1 |
| tcp | 83.3 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 0 | 1 | 0.0% |
| http | 37 | 37 | 0 | 100.0% |
| hysteria2 | 12 | 10 | 2 | 83.3% |
| shadowsocks | 329 | 265 | 64 | 80.5% |
| socks | 8 | 8 | 0 | 100.0% |
| trojan | 4 | 2 | 2 | 50.0% |
| vless | 256 | 182 | 74 | 71.1% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 96 |
| speed:ClientOSError | 11 |
| speed:TimeoutError | 7 |
| cn-block:ClientOSError | 6 |
| 204:TimeoutError | 6 |
| 204:ClientOSError | 5 |
| 204:ProxyError | 5 |
| geo:ClientOSError | 4 |
| cn-block:TimeoutError | 1 |
| geo:ProxyError | 1 |
| speed:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 7170 |
| ConnectionRefusedError | 1022 |
| gaierror | 260 |
| OSError | 237 |
| SSRFBlocked | 5 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.999 | prefer | 45 | 1.0 | 506 |
| Au1rxx-base64 | 0.946 | prefer | 279 | 0.878 | 1752 |
| Surfboard-tg-mixed | 0.836 | prefer | 195 | 0.759 | 8004 |
| mheidari-all | 0.596 | observe | 120 | 0.517 | 14961 |
| ninja-vless | 0.327 | observe | 1 | 1.0 | 1791 |
| tg-V2SayFree | 0.269 | observe | 3 | 0.667 | 21 |
| xiaoji235-airport-v2ray-all | 0.259 | observe | 3 | 0.333 | 6752 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4718 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 11781 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| DeltaKronecker-all | 0.025 | observe | 0 | None | 1 | 0 |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| tg-VmessProtocol | 0.025 | observe | 0 | None | 1 | 0 |
| ermaozi-get_subscribe | 0.145 | observe | 1 | 0.0 | 0 | 427 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 484 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 479 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 362 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 340 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 339 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 331 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 309 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 304 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 228 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 215 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| xiaoji235-airport-v2ray-all | 0.333 | 1 | 2 | 3 |
| mheidari-all | 0.517 | 62 | 58 | 120 |
| tg-V2SayFree | 0.667 | 2 | 1 | 3 |
| Surfboard-tg-mixed | 0.759 | 148 | 47 | 195 |
| Au1rxx-base64 | 0.878 | 245 | 34 | 279 |
| ninja-vless | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 45 | 0 | 45 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14961 | yes | 4.39 | 0 |
| SoliSpirit-all | 11781 | yes | 2.14 | 0 |
| Surfboard-tg-mixed | 8004 | yes | 3.49 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.26 | 0 |
| barry-far-vless | 5767 | yes | 1.81 | 0 |
| Surfboard-tg-vless | 5494 | yes | 3.33 | 0 |
| 10ium-ScrapeCategorize-Vless | 4718 | yes | 0.72 | 0 |
| mahdibland-V2RayAggregator | 4461 | yes | 2.22 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 1.33 | 0 |
| ninja-vless | 1791 | yes | 2.3 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| verified_downtrend_4_runs | verified output decreased for 4 consecutive runs |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| anytls | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 96 |
| speed | 19 |
| 204 | 16 |
| cn-block | 7 |
| geo | 5 |
