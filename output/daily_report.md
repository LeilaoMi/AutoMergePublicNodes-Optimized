# AutoNodes 每日报告

生成时间：2026-12-27 06:07:05

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 76025 |
| 去重后节点数 | 26320 |
| TCP 可达数 | 3000 |
| 真测通过数 | 2282 |
| verified 输出数 | 3 |
| global 输出数 | 300 |
| all 输出数 | 26320 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 33.6 |
| fetch | 6.8 |
| generate | 11.9 |
| geo | 1.6 |
| probe | 88.3 |
| real_test | 172.0 |
| tcp | 61.4 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 3 | 2 | 1 | 66.7% |
| hysteria2 | 9 | 8 | 1 | 88.9% |
| shadowsocks | 1774 | 1714 | 60 | 96.6% |
| socks | 5 | 5 | 0 | 100.0% |
| vless | 582 | 553 | 29 | 95.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 73 |
| 204:ProxyError | 8 |
| 204:TimeoutError | 3 |
| speed:TimeoutError | 2 |
| geo:TimeoutError | 2 |
| speed:ClientPayloadError | 1 |
| speed:ProxyError | 1 |
| geo:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 5733 |
| TimeoutError | 2630 |
| ConnectionRefusedError | 629 |
| OSError | 95 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 1452 | 0.975 | 16662 |
| Au1rxx-base64 | 1.0 | prefer | 470 | 0.947 | 1995 |
| Surfboard-tg-mixed | 1.0 | prefer | 440 | 0.936 | 7542 |
| ermaozi | 0.475 | observe | 7 | 0.857 | 640 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| peasoft-NoMoreWalls | 0.319 | observe | 2 | 1.0 | 202 |
| tg-V2SayFree | 0.256 | observe | 1 | 1.0 | 26 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4819 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 10 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 10 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 18 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 18 | 连续死亡次数 >= 2 |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 10 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 10 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi | 0.857 | 6 | 1 | 7 |
| Surfboard-tg-mixed | 0.936 | 412 | 28 | 440 |
| Au1rxx-base64 | 0.947 | 445 | 25 | 470 |
| mheidari-all | 0.975 | 1415 | 37 | 1452 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| tg-V2SayFree | 1.0 | 1 | 0 | 1 |
| peasoft-NoMoreWalls | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16662 | yes | 5.84 | 0 |
| SoliSpirit-all | 8792 | yes | 5.02 | 0 |
| Surfboard-tg-mixed | 7542 | yes | 5.3 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.69 | 0 |
| 10ium-ScrapeCategorize-Vless | 4819 | yes | 4.6 | 0 |
| barry-far-vless | 4590 | yes | 4.36 | 0 |
| Surfboard-tg-vless | 4399 | yes | 4.76 | 0 |
| mahdibland-V2RayAggregator | 4288 | yes | 3.35 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 3.44 | 0 |
| Au1rxx-base64 | 1995 | yes | 1.1 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 73 |
| 204 | 11 |
| speed | 4 |
| geo | 3 |
