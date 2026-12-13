# AutoNodes 每日报告

生成时间：2026-12-13 04:46:07

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 4/83 |
| 原始节点数 | 80192 |
| 去重后节点数 | 28592 |
| TCP 可达数 | 3000 |
| 真测通过数 | 490 |
| verified 输出数 | 39 |
| global 输出数 | 300 |
| all 输出数 | 28592 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 32.0 |
| fetch | 5.4 |
| generate | 11.3 |
| geo | 1.5 |
| probe | 81.6 |
| real_test | 76.7 |
| tcp | 85.8 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 3 | 0 | 100.0% |
| http | 20 | 20 | 0 | 100.0% |
| hysteria2 | 18 | 16 | 2 | 88.9% |
| shadowsocks | 303 | 246 | 57 | 81.2% |
| socks | 5 | 5 | 0 | 100.0% |
| trojan | 15 | 13 | 2 | 86.7% |
| vless | 233 | 192 | 41 | 82.4% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 75 |
| speed:TimeoutError | 10 |
| cn-block:TimeoutError | 3 |
| 204:TimeoutError | 3 |
| geo:ClientOSError | 2 |
| speed:ClientOSError | 2 |
| geo:TimeoutError | 2 |
| 204:ClientOSError | 2 |
| cn-block:ClientOSError | 1 |
| 204:ProxyError | 1 |
| cn-block:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 7203 |
| ConnectionRefusedError | 1051 |
| OSError | 237 |
| gaierror | 187 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.972 | prefer | 21 | 1.0 | 390 |
| Au1rxx-base64 | 0.919 | prefer | 343 | 0.854 | 1665 |
| Surfboard-tg-mixed | 0.875 | prefer | 174 | 0.799 | 8322 |
| mheidari-all | 0.784 | prefer | 52 | 0.712 | 15107 |
| tg-LonUp_M | 0.318 | observe | 2 | 1.0 | 165 |
| ermaozi-get_subscribe | 0.269 | observe | 1 | 1.0 | 346 |
| xiaoji235-airport-v2ray-all | 0.259 | observe | 3 | 0.333 | 6752 |
| Pawdroid | 0.256 | observe | 1 | 1.0 | 13 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4969 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3997 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 6 |
| tg-VmessProtocol | 0.175 | observe | 0 | None | 0 | 2 |
| tg-freeiranianv2rey | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 500 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 495 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 378 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 356 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 355 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 347 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 325 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 320 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 244 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 231 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.333 | 1 | 2 | 3 |
| mheidari-all | 0.712 | 37 | 15 | 52 |
| Surfboard-tg-mixed | 0.799 | 139 | 35 | 174 |
| Au1rxx-base64 | 0.854 | 293 | 50 | 343 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| Pawdroid | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 2 | 0 | 2 |
| ermaozi | 1.0 | 21 | 0 | 21 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15107 | yes | 4.94 | 0 |
| SoliSpirit-all | 12896 | yes | 1.38 | 0 |
| Surfboard-tg-mixed | 8322 | yes | 3.58 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.97 | 0 |
| barry-far-vless | 5602 | yes | 0.41 | 0 |
| Surfboard-tg-vless | 5388 | yes | 3.35 | 0 |
| 10ium-ScrapeCategorize-Vless | 4969 | yes | 0.67 | 0 |
| mahdibland-V2RayAggregator | 4470 | yes | 2.59 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 0.48 | 0 |
| ninja-vless | 1791 | yes | 2.68 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 75 |
| speed | 12 |
| 204 | 6 |
| cn-block | 5 |
| geo | 4 |
