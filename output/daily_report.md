# AutoNodes 每日报告

生成时间：2026-12-27 13:43:51

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 3/1 |
| 清理建议：优先/观察 | 0/85 |
| 原始节点数 | 76557 |
| 去重后节点数 | 26661 |
| TCP 可达数 | 3000 |
| 真测通过数 | 972 |
| verified 输出数 | 2 |
| global 输出数 | 300 |
| all 输出数 | 26661 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 28.3 |
| fetch | 4.6 |
| generate | 9.5 |
| geo | 1.4 |
| probe | 69.3 |
| real_test | 140.7 |
| tcp | 59.1 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| http | 2 | 0 | 2 | 0.0% |
| hysteria2 | 10 | 6 | 4 | 60.0% |
| shadowsocks | 1819 | 745 | 1074 | 41.0% |
| socks | 3 | 0 | 3 | 0.0% |
| trojan | 1 | 0 | 1 | 0.0% |
| vless | 481 | 220 | 261 | 45.7% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 1261 |
| test_one_timeout:15.0s | 58 |
| speed:TimeoutError | 16 |
| 204:ProxyError | 4 |
| 204:TimeoutError | 3 |
| speed:ClientOSError | 1 |
| speed:ClientPayloadError | 1 |
| 204:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4819 |
| TimeoutError | 2817 |
| ConnectionRefusedError | 711 |
| OSError | 241 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.557 | observe | 472 | 0.477 | 1996 |
| mheidari-all | 0.525 | observe | 1395 | 0.444 | 17304 |
| Surfboard-tg-mixed | 0.369 | observe | 438 | 0.288 | 7474 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4893 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1996 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3997 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4433 |
| barry-far-vless | 0.255 | observe | 0 | None | 4623 |
| mahdibland-V2RayAggregator | 0.255 | observe | 0 | None | 4288 |
| ninja-vless | 0.245 | observe | 0 | None | 1757 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 11 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 11 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 19 | 0 |
| ermaozi | 0.093 | downweight | 6 | 0.0 | 0 | 630 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 19 | 连续死亡次数 >= 2 |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 11 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 11 | 连续死亡次数 >= 2 |
| downweight | ermaozi | 0.093 | 6 | 0.0 | 0 | 已测数量 >= 5 且评分偏低 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 1 | 1 |
| SoliSpirit-all | 0.0 | 0 | 2 | 2 |
| ermaozi | 0.0 | 0 | 6 | 6 |
| Surfboard-tg-mixed | 0.288 | 126 | 312 | 438 |
| tg-LonUp_M | 0.333 | 1 | 2 | 3 |
| mheidari-all | 0.444 | 620 | 775 | 1395 |
| Au1rxx-base64 | 0.477 | 225 | 247 | 472 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17304 | yes | 2.48 | 0 |
| SoliSpirit-all | 8595 | yes | 3.76 | 0 |
| Surfboard-tg-mixed | 7474 | yes | 3.61 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.12 | 0 |
| 10ium-ScrapeCategorize-Vless | 4893 | yes | 2.81 | 0 |
| barry-far-vless | 4623 | yes | 2.63 | 0 |
| Surfboard-tg-vless | 4433 | yes | 2.91 | 0 |
| mahdibland-V2RayAggregator | 4288 | yes | 0.97 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 3.5 | 0 |
| Au1rxx-base64 | 1996 | yes | 1.0 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| real_ok_drop_50pct | real-test ok dropped from 2282 to 972 |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| trojan | 0.0 |
| socks | 0.0 |
| http | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 1279 |
| test_one_timeout | 58 |
| 204 | 8 |
