# AutoNodes 每日报告

生成时间：2026-12-01 02:40:38

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/107 |
| 清理建议：禁用/降权 | 19/0 |
| 清理建议：优先/观察 | 4/84 |
| 原始节点数 | 78875 |
| 去重后节点数 | 27523 |
| TCP 可达数 | 3000 |
| 真测通过数 | 581 |
| verified 输出数 | 55 |
| global 输出数 | 300 |
| all 输出数 | 27523 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 30.4 |
| fetch | 5.9 |
| generate | 12.6 |
| geo | 1.6 |
| probe | 92.3 |
| real_test | 89.4 |
| tcp | 84.6 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 0 | 1 | 0.0% |
| http | 20 | 20 | 0 | 100.0% |
| hysteria2 | 24 | 23 | 1 | 95.8% |
| shadowsocks | 332 | 289 | 43 | 87.0% |
| socks | 5 | 5 | 0 | 100.0% |
| trojan | 7 | 6 | 1 | 85.7% |
| vless | 344 | 243 | 101 | 70.6% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 107 |
| speed:ClientOSError | 9 |
| speed:TimeoutError | 7 |
| 204:ProxyError | 6 |
| cn-block:ClientOSError | 5 |
| 204:TimeoutError | 4 |
| cn-block:TimeoutError | 4 |
| geo:ProxyError | 3 |
| speed:ProxyError | 1 |
| 204:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 7152 |
| ConnectionRefusedError | 938 |
| OSError | 238 |
| gaierror | 207 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.975 | prefer | 22 | 1.0 | 420 |
| Surfboard-tg-mixed | 0.89 | prefer | 198 | 0.813 | 8271 |
| mheidari-all | 0.887 | prefer | 117 | 0.812 | 14630 |
| Au1rxx-base64 | 0.852 | prefer | 391 | 0.78 | 1830 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6752 |
| ripaojiedian-freenode | 0.256 | observe | 1 | 1.0 | 20 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4881 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12252 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5416 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| DeltaKronecker-all | 0.025 | observe | 0 | None | 1 | 0 |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| tg-VmessProtocol | 0.025 | observe | 0 | None | 1 | 0 |
| ermaozi-get_subscribe | 0.142 | observe | 1 | 0.0 | 0 | 365 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 482 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 477 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 360 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 338 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 337 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 329 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 307 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 302 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 226 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 213 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| ninja-vless | 0.0 | 0 | 1 | 1 |
| Au1rxx-base64 | 0.78 | 305 | 86 | 391 |
| mheidari-all | 0.812 | 95 | 22 | 117 |
| Surfboard-tg-mixed | 0.813 | 161 | 37 | 198 |
| ripaojiedian-freenode | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |
| ermaozi | 1.0 | 22 | 0 | 22 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14630 | yes | 5.24 | 0 |
| SoliSpirit-all | 12252 | yes | 2.88 | 0 |
| Surfboard-tg-mixed | 8271 | yes | 3.5 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.78 | 0 |
| barry-far-vless | 5596 | yes | 0.9 | 0 |
| Surfboard-tg-vless | 5416 | yes | 3.03 | 0 |
| 10ium-ScrapeCategorize-Vless | 4881 | yes | 3.07 | 0 |
| mahdibland-V2RayAggregator | 4461 | yes | 2.77 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 1.84 | 0 |
| Au1rxx-base64 | 1830 | yes | 0.44 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| anytls | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 107 |
| speed | 17 |
| 204 | 11 |
| cn-block | 9 |
| geo | 3 |
