# AutoNodes 每日报告

生成时间：2026-11-29 07:47:44

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 19/0 |
| 清理建议：优先/观察 | 4/84 |
| 原始节点数 | 77898 |
| 去重后节点数 | 26980 |
| TCP 可达数 | 3000 |
| 真测通过数 | 366 |
| verified 输出数 | 57 |
| global 输出数 | 300 |
| all 输出数 | 26980 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 36.0 |
| fetch | 7.1 |
| generate | 16.6 |
| geo | 1.8 |
| probe | 105.7 |
| real_test | 86.7 |
| tcp | 80.5 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 1 | 1 | 50.0% |
| http | 27 | 27 | 0 | 100.0% |
| hysteria2 | 9 | 9 | 0 | 100.0% |
| shadowsocks | 298 | 230 | 68 | 77.2% |
| socks | 11 | 11 | 0 | 100.0% |
| trojan | 6 | 2 | 4 | 33.3% |
| vless | 167 | 97 | 70 | 58.1% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 91 |
| speed:ClientOSError | 12 |
| 204:ProxyError | 8 |
| cn-block:ClientOSError | 7 |
| speed:TimeoutError | 7 |
| cn-block:ProxyError | 6 |
| cn-block:TimeoutError | 6 |
| 204:ClientOSError | 2 |
| geo:ClientOSError | 2 |
| geo:TimeoutError | 1 |
| 204:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6652 |
| ConnectionRefusedError | 955 |
| OSError | 252 |
| gaierror | 217 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.986 | prefer | 30 | 1.0 | 429 |
| Surfboard-tg-mixed | 0.789 | prefer | 256 | 0.711 | 8292 |
| Au1rxx-base64 | 0.782 | prefer | 137 | 0.715 | 1751 |
| mheidari-all | 0.767 | prefer | 94 | 0.691 | 14042 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6752 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4978 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 11744 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5426 |
| barry-far-vless | 0.255 | observe | 0 | None | 5647 |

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
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 4 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 479 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 474 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 357 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 335 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 334 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 326 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 304 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 299 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 223 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 210 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.5 | 1 | 1 | 2 |
| mheidari-all | 0.691 | 65 | 29 | 94 |
| Surfboard-tg-mixed | 0.711 | 182 | 74 | 256 |
| Au1rxx-base64 | 0.715 | 98 | 39 | 137 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 30 | 0 | 30 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14042 | yes | 4.78 | 0 |
| SoliSpirit-all | 11744 | yes | 4.75 | 0 |
| Surfboard-tg-mixed | 8292 | yes | 5.15 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 3.2 | 0 |
| barry-far-vless | 5647 | yes | 3.08 | 0 |
| Surfboard-tg-vless | 5426 | yes | 3.54 | 0 |
| 10ium-ScrapeCategorize-Vless | 4978 | yes | 3.33 | 0 |
| mahdibland-V2RayAggregator | 4407 | yes | 3.2 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 3.51 | 0 |
| ninja-vless | 1791 | yes | 3.32 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 91 |
| cn-block | 19 |
| speed | 19 |
| 204 | 11 |
| geo | 3 |
