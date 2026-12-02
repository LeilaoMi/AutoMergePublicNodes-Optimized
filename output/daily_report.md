# AutoNodes 每日报告

生成时间：2026-12-02 03:07:53

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/107 |
| 清理建议：禁用/降权 | 19/0 |
| 清理建议：优先/观察 | 4/84 |
| 原始节点数 | 79271 |
| 去重后节点数 | 28083 |
| TCP 可达数 | 3000 |
| 真测通过数 | 583 |
| verified 输出数 | 47 |
| global 输出数 | 300 |
| all 输出数 | 28083 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 27.6 |
| fetch | 5.6 |
| generate | 12.3 |
| geo | 1.3 |
| probe | 87.9 |
| real_test | 74.5 |
| tcp | 81.5 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 28 | 28 | 0 | 100.0% |
| hysteria2 | 16 | 16 | 0 | 100.0% |
| shadowsocks | 347 | 306 | 41 | 88.2% |
| socks | 4 | 3 | 1 | 75.0% |
| trojan | 9 | 6 | 3 | 66.7% |
| vless | 270 | 227 | 43 | 84.1% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 59 |
| speed:ClientOSError | 8 |
| geo:ClientOSError | 5 |
| 204:ClientOSError | 3 |
| speed:TimeoutError | 3 |
| 204:ProxyError | 3 |
| cn-block:ClientOSError | 2 |
| cn-block:TimeoutError | 2 |
| 204:TimeoutError | 2 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6833 |
| ConnectionRefusedError | 1080 |
| gaierror | 312 |
| OSError | 239 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.993 | prefer | 264 | 0.92 | 1890 |
| ermaozi | 0.987 | prefer | 30 | 1.0 | 466 |
| Surfboard-tg-mixed | 0.946 | prefer | 274 | 0.869 | 8032 |
| mheidari-all | 0.792 | prefer | 102 | 0.716 | 15274 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6752 |
| tg-oneclickvpnkeys | 0.259 | observe | 1 | 1.0 | 92 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4883 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 11947 |
| barry-far-vless | 0.255 | observe | 0 | None | 5652 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| DeltaKronecker-all | 0.025 | observe | 0 | None | 1 | 0 |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| tg-VmessProtocol | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 12 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 483 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 478 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 361 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 339 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 338 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 330 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 308 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 303 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 227 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 214 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-vless | 0.0 | 0 | 1 | 1 |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| mheidari-all | 0.716 | 73 | 29 | 102 |
| Surfboard-tg-mixed | 0.869 | 238 | 36 | 274 |
| Au1rxx-base64 | 0.92 | 243 | 21 | 264 |
| tg-oneclickvpnkeys | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 30 | 0 | 30 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15274 | yes | 5.16 | 0 |
| SoliSpirit-all | 11947 | yes | 3.99 | 0 |
| Surfboard-tg-mixed | 8032 | yes | 3.67 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 3.64 | 0 |
| barry-far-vless | 5652 | yes | 2.45 | 0 |
| Surfboard-tg-vless | 5472 | yes | 0.84 | 0 |
| 10ium-ScrapeCategorize-Vless | 4883 | yes | 2.71 | 0 |
| mahdibland-V2RayAggregator | 4461 | yes | 2.83 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 2.78 | 0 |
| Au1rxx-base64 | 1890 | yes | 2.93 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 59 |
| speed | 11 |
| 204 | 8 |
| geo | 6 |
| cn-block | 4 |
