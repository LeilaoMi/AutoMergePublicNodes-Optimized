# AutoNodes 每日报告

生成时间：2026-12-05 20:46:31

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 78690 |
| 去重后节点数 | 28068 |
| TCP 可达数 | 3000 |
| 真测通过数 | 340 |
| verified 输出数 | 63 |
| global 输出数 | 300 |
| all 输出数 | 28068 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 42.0 |
| fetch | 4.9 |
| generate | 11.4 |
| geo | 1.4 |
| probe | 79.9 |
| real_test | 68.3 |
| tcp | 82.5 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 5 | 5 | 0 | 100.0% |
| http | 17 | 17 | 0 | 100.0% |
| hysteria2 | 25 | 17 | 8 | 68.0% |
| shadowsocks | 111 | 96 | 15 | 86.5% |
| trojan | 8 | 8 | 0 | 100.0% |
| vless | 267 | 197 | 70 | 73.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 41 |
| 204:TimeoutError | 16 |
| cn-block:ClientOSError | 9 |
| cn-block:TimeoutError | 8 |
| speed:TimeoutError | 6 |
| 204:ProxyError | 5 |
| speed:ClientOSError | 5 |
| geo:TimeoutError | 1 |
| cn-block:ProxyError | 1 |
| 204:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 7045 |
| ConnectionRefusedError | 1063 |
| gaierror | 251 |
| OSError | 237 |
| SSRFBlocked | 2 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.911 | prefer | 266 | 0.842 | 1788 |
| ermaozi | 0.87 | prefer | 17 | 1.0 | 385 |
| mheidari-all | 0.703 | prefer | 128 | 0.625 | 14828 |
| SoliSpirit-all | 0.593 | observe | 7 | 1.0 | 12238 |
| Surfboard-tg-mixed | 0.547 | observe | 9 | 0.778 | 8216 |
| ermaozi-get_subscribe | 0.412 | observe | 4 | 1.0 | 311 |
| tg-oneclickvpnkeys | 0.259 | observe | 1 | 1.0 | 108 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4657 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5315 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 7 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 4 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 488 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 483 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 366 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 344 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 343 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 335 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 313 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 308 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 232 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 219 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ninja-vless | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.625 | 80 | 48 | 128 |
| Surfboard-tg-mixed | 0.778 | 7 | 2 | 9 |
| Au1rxx-base64 | 0.842 | 224 | 42 | 266 |
| tg-oneclickvpnkeys | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 4 | 0 | 4 |
| SoliSpirit-all | 1.0 | 7 | 0 | 7 |
| ermaozi | 1.0 | 17 | 0 | 17 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14828 | yes | 4.26 | 0 |
| SoliSpirit-all | 12238 | yes | 2.71 | 0 |
| Surfboard-tg-mixed | 8216 | yes | 3.33 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.99 | 0 |
| barry-far-vless | 5534 | yes | 0.98 | 0 |
| Surfboard-tg-vless | 5315 | yes | 2.05 | 0 |
| 10ium-ScrapeCategorize-Vless | 4657 | yes | 2.23 | 0 |
| mahdibland-V2RayAggregator | 4437 | yes | 2.16 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 0.81 | 0 |
| ninja-vless | 1791 | yes | 2.47 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 41 |
| 204 | 22 |
| cn-block | 18 |
| speed | 11 |
| geo | 1 |
