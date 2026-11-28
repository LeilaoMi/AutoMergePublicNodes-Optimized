# AutoNodes 每日报告

生成时间：2026-11-28 20:23:38

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 19/0 |
| 清理建议：优先/观察 | 4/84 |
| 原始节点数 | 78309 |
| 去重后节点数 | 27276 |
| TCP 可达数 | 3000 |
| 真测通过数 | 301 |
| verified 输出数 | 58 |
| global 输出数 | 300 |
| all 输出数 | 27276 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 28.6 |
| fetch | 4.3 |
| generate | 8.5 |
| geo | 1.4 |
| probe | 77.0 |
| real_test | 78.2 |
| tcp | 82.7 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| http | 21 | 20 | 1 | 95.2% |
| hysteria2 | 10 | 10 | 0 | 100.0% |
| shadowsocks | 258 | 184 | 74 | 71.3% |
| socks | 7 | 6 | 1 | 85.7% |
| trojan | 1 | 1 | 0 | 100.0% |
| vless | 158 | 85 | 73 | 53.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 99 |
| 204:TimeoutError | 13 |
| 204:ProxyError | 8 |
| speed:TimeoutError | 8 |
| cn-block:ClientOSError | 6 |
| speed:ClientOSError | 4 |
| cn-block:TimeoutError | 3 |
| 204:ClientOSError | 2 |
| sing-box exited 1: [31mFATAL[0m[0000] create service: initialize outbound[0]: uTLS is required by reality client | 1 |
| geo:ProxyError | 1 |
| cn-block:ProxyError | 1 |
| speed:ClientPayloadError | 1 |
| geo:TimeoutError | 1 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6944 |
| ConnectionRefusedError | 956 |
| OSError | 253 |
| gaierror | 172 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.972 | prefer | 20 | 1.0 | 430 |
| Au1rxx-base64 | 0.761 | prefer | 121 | 0.694 | 1751 |
| Surfboard-tg-mixed | 0.733 | prefer | 214 | 0.654 | 8381 |
| mheidari-all | 0.705 | prefer | 94 | 0.628 | 14375 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6752 |
| ermaozi-get_subscribe | 0.269 | observe | 1 | 1.0 | 346 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4978 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3996 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 11771 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5365 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| DeltaKronecker-all | 0.025 | observe | 0 | None | 1 | 0 |
| tg-VmessProtocol | 0.025 | observe | 0 | None | 1 | 0 |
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
| disable | tg-Letiranbreath | 0.0 | 0 | None | 478 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 473 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 356 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 334 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 333 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 325 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 303 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 298 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 222 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 209 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mahdibland-V2RayAggregator | 0.0 | 0 | 1 | 1 |
| tg-LonUp_M | 0.5 | 2 | 2 | 4 |
| mheidari-all | 0.628 | 59 | 35 | 94 |
| Surfboard-tg-mixed | 0.654 | 140 | 74 | 214 |
| Au1rxx-base64 | 0.694 | 84 | 37 | 121 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 20 | 0 | 20 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14375 | yes | 2.91 | 0 |
| SoliSpirit-all | 11771 | yes | 1.4 | 0 |
| Surfboard-tg-mixed | 8381 | yes | 1.95 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.75 | 0 |
| barry-far-vless | 5545 | yes | 0.56 | 0 |
| Surfboard-tg-vless | 5365 | yes | 2.08 | 0 |
| 10ium-ScrapeCategorize-Vless | 4978 | yes | 0.69 | 0 |
| mahdibland-V2RayAggregator | 4526 | yes | 1.26 | 0 |
| MatinGhanbari-all-sub | 3996 | yes | 0.74 | 0 |
| ninja-vless | 1791 | yes | 1.75 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 99 |
| 204 | 23 |
| speed | 13 |
| cn-block | 10 |
| geo | 3 |
| sing-box exited 1 | 1 |
