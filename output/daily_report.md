# AutoNodes 每日报告

生成时间：2026-12-10 03:26:35

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 79509 |
| 去重后节点数 | 28777 |
| TCP 可达数 | 3000 |
| 真测通过数 | 589 |
| verified 输出数 | 47 |
| global 输出数 | 300 |
| all 输出数 | 28777 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 22.0 |
| fetch | 7.1 |
| generate | 16.3 |
| geo | 1.6 |
| probe | 98.8 |
| real_test | 83.3 |
| tcp | 82.0 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 2 | 1 | 66.7% |
| http | 22 | 22 | 0 | 100.0% |
| hysteria2 | 23 | 23 | 0 | 100.0% |
| shadowsocks | 368 | 325 | 43 | 88.3% |
| socks | 5 | 5 | 0 | 100.0% |
| trojan | 13 | 11 | 2 | 84.6% |
| vless | 289 | 207 | 82 | 71.6% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 62 |
| speed:ClientOSError | 46 |
| speed:TimeoutError | 6 |
| cn-block:ClientOSError | 3 |
| geo:ClientOSError | 2 |
| cn-block:TimeoutError | 2 |
| 204:ProxyError | 2 |
| geo:ProxyError | 2 |
| 204:ClientOSError | 1 |
| cn-block:ProxyError | 1 |
| 204:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6790 |
| ConnectionRefusedError | 1047 |
| gaierror | 291 |
| OSError | 238 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.97 | prefer | 304 | 0.905 | 1689 |
| ermaozi | 0.97 | prefer | 20 | 1.0 | 386 |
| Surfboard-tg-mixed | 0.901 | prefer | 299 | 0.823 | 8288 |
| mheidari-all | 0.617 | observe | 93 | 0.538 | 15585 |
| tg-oneclickvpnkeys | 0.315 | observe | 2 | 1.0 | 96 |
| peasoft-NoMoreWalls | 0.258 | observe | 1 | 1.0 | 86 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4772 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3997 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12417 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5358 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 11 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 4 |
| tg-VmessProtocol | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 495 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 490 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 373 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 351 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 350 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 342 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 320 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 315 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 239 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 226 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 2 | 2 |
| ermaozi-get_subscribe | 0.5 | 1 | 1 | 2 |
| mheidari-all | 0.538 | 50 | 43 | 93 |
| Surfboard-tg-mixed | 0.823 | 246 | 53 | 299 |
| Au1rxx-base64 | 0.905 | 275 | 29 | 304 |
| peasoft-NoMoreWalls | 1.0 | 1 | 0 | 1 |
| tg-oneclickvpnkeys | 1.0 | 2 | 0 | 2 |
| ermaozi | 1.0 | 20 | 0 | 20 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15585 | yes | 6.43 | 0 |
| SoliSpirit-all | 12417 | yes | 2.95 | 0 |
| Surfboard-tg-mixed | 8288 | yes | 4.15 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 2.5 | 0 |
| barry-far-vless | 5533 | yes | 1.45 | 0 |
| Surfboard-tg-vless | 5358 | yes | 3.88 | 0 |
| 10ium-ScrapeCategorize-Vless | 4772 | yes | 1.77 | 0 |
| mahdibland-V2RayAggregator | 4427 | yes | 2.98 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 1.55 | 0 |
| ninja-vless | 1791 | yes | 3.11 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 62 |
| speed | 52 |
| cn-block | 6 |
| geo | 4 |
| 204 | 4 |
