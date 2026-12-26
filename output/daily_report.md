# AutoNodes 每日报告

生成时间：2026-12-26 13:34:00

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 76011 |
| 去重后节点数 | 25904 |
| TCP 可达数 | 3000 |
| 真测通过数 | 2125 |
| verified 输出数 | 4 |
| global 输出数 | 300 |
| all 输出数 | 25904 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 27.9 |
| fetch | 7.6 |
| generate | 11.5 |
| geo | 1.5 |
| probe | 91.4 |
| real_test | 171.2 |
| tcp | 57.4 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 10 | 8 | 2 | 80.0% |
| shadowsocks | 1544 | 1473 | 71 | 95.4% |
| socks | 2 | 2 | 0 | 100.0% |
| trojan | 3 | 3 | 0 | 100.0% |
| vless | 664 | 639 | 25 | 96.2% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 80 |
| 204:ProxyError | 7 |
| 204:TimeoutError | 5 |
| speed:TimeoutError | 3 |
| geo:TimeoutError | 3 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4225 |
| TimeoutError | 2976 |
| ConnectionRefusedError | 752 |
| OSError | 243 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 1269 | 0.959 | 16095 |
| Au1rxx-base64 | 1.0 | prefer | 533 | 0.977 | 1994 |
| Surfboard-tg-mixed | 0.996 | prefer | 416 | 0.918 | 7557 |
| ermaozi | 0.336 | observe | 2 | 1.0 | 619 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| tg-LonUp_M | 0.26 | observe | 1 | 1.0 | 136 |
| tg-V2SayFree | 0.256 | observe | 1 | 1.0 | 26 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4819 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1994 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 8 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 8 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 16 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 16 | 连续死亡次数 >= 2 |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 8 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 8 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.918 | 382 | 34 | 416 |
| mheidari-all | 0.959 | 1217 | 52 | 1269 |
| Au1rxx-base64 | 0.977 | 521 | 12 | 533 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| tg-V2SayFree | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16095 | yes | 4.27 | 0 |
| SoliSpirit-all | 8662 | yes | 4.51 | 0 |
| Surfboard-tg-mixed | 7557 | yes | 6.05 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 5.2 | 0 |
| 10ium-ScrapeCategorize-Vless | 4819 | yes | 4.71 | 0 |
| mahdibland-V2RayAggregator | 4787 | yes | 2.3 | 0 |
| barry-far-vless | 4671 | yes | 4.94 | 0 |
| Surfboard-tg-vless | 4471 | yes | 5.1 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 3.66 | 0 |
| Au1rxx-base64 | 1994 | yes | 3.59 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 80 |
| 204 | 12 |
| speed | 3 |
| geo | 3 |
