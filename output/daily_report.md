# AutoNodes 每日报告

生成时间：2026-12-10 23:12:52

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 5/82 |
| 原始节点数 | 79717 |
| 去重后节点数 | 28801 |
| TCP 可达数 | 3000 |
| 真测通过数 | 491 |
| verified 输出数 | 30 |
| global 输出数 | 300 |
| all 输出数 | 28801 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 38.3 |
| fetch | 7.4 |
| generate | 16.1 |
| geo | 1.5 |
| probe | 96.3 |
| real_test | 79.1 |
| tcp | 82.8 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 2 | 0 | 100.0% |
| http | 30 | 30 | 0 | 100.0% |
| hysteria2 | 22 | 21 | 1 | 95.5% |
| shadowsocks | 307 | 267 | 40 | 87.0% |
| socks | 5 | 4 | 1 | 80.0% |
| trojan | 8 | 7 | 1 | 87.5% |
| vless | 193 | 164 | 29 | 85.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 46 |
| 204:ProxyError | 5 |
| 204:ClientOSError | 5 |
| cn-block:TimeoutError | 4 |
| 204:TimeoutError | 3 |
| cn-block:ClientOSError | 3 |
| speed:TimeoutError | 2 |
| speed:ClientOSError | 2 |
| geo:TimeoutError | 1 |
| cn-block:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6882 |
| ConnectionRefusedError | 1115 |
| gaierror | 291 |
| OSError | 240 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 0.982 | prefer | 59 | 0.915 | 15473 |
| Au1rxx-base64 | 0.966 | prefer | 222 | 0.901 | 1715 |
| Surfboard-tg-mixed | 0.9 | prefer | 254 | 0.823 | 8288 |
| zhangkai | 0.856 | prefer | 17 | 1.0 | 27 |
| ermaozi-get_subscribe | 0.736 | prefer | 13 | 1.0 | 371 |
| tg-LonUp_M | 0.262 | observe | 1 | 1.0 | 171 |
| tg-oneclickvpnkeys | 0.259 | observe | 1 | 1.0 | 88 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4901 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12728 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-ShadowsocksM | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 5 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-VmessProtocol | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 496 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 491 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 374 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 352 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 351 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 343 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 321 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 316 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 240 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 227 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.823 | 209 | 45 | 254 |
| Au1rxx-base64 | 0.901 | 200 | 22 | 222 |
| mheidari-all | 0.915 | 54 | 5 | 59 |
| tg-oneclickvpnkeys | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 13 | 0 | 13 |
| zhangkai | 1.0 | 17 | 0 | 17 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15473 | yes | 5.45 | 0 |
| SoliSpirit-all | 12728 | yes | 3.05 | 0 |
| Surfboard-tg-mixed | 8288 | yes | 4.39 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 2.53 | 0 |
| barry-far-vless | 5572 | yes | 0.89 | 0 |
| Surfboard-tg-vless | 5358 | yes | 4.02 | 0 |
| 10ium-ScrapeCategorize-Vless | 4901 | yes | 1.12 | 0 |
| mahdibland-V2RayAggregator | 4429 | yes | 3.82 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 1.8 | 0 |
| ninja-vless | 1791 | yes | 0.75 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 46 |
| 204 | 13 |
| cn-block | 8 |
| speed | 4 |
| geo | 1 |
