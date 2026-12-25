# AutoNodes 每日报告

生成时间：2026-12-25 06:33:27

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 4/82 |
| 原始节点数 | 83033 |
| 去重后节点数 | 30444 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1470 |
| verified 输出数 | 4 |
| global 输出数 | 300 |
| all 输出数 | 30444 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 26.5 |
| fetch | 8.3 |
| generate | 16.5 |
| geo | 1.6 |
| probe | 99.4 |
| real_test | 127.8 |
| tcp | 57.0 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 4 | 0 | 100.0% |
| http | 98 | 98 | 0 | 100.0% |
| hysteria2 | 7 | 7 | 0 | 100.0% |
| shadowsocks | 449 | 434 | 15 | 96.7% |
| socks | 3 | 3 | 0 | 100.0% |
| trojan | 3 | 2 | 1 | 66.7% |
| vless | 973 | 922 | 51 | 94.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 35 |
| 204:ProxyError | 12 |
| speed:TimeoutError | 11 |
| 204:TimeoutError | 6 |
| geo:TimeoutError | 1 |
| 204:ClientOSError | 1 |
| geo:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 3255 |
| ResolutionError | 2965 |
| ConnectionRefusedError | 829 |
| OSError | 245 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 928 | 0.952 | 19109 |
| Au1rxx-base64 | 1.0 | prefer | 332 | 0.976 | 1992 |
| zhangkai | 1.0 | prefer | 99 | 1.0 | 264 |
| Surfboard-tg-mixed | 0.992 | prefer | 169 | 0.917 | 7536 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| ermaozi-get_subscribe | 0.328 | observe | 2 | 1.0 | 408 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| tg-V2SayFree | 0.312 | observe | 2 | 1.0 | 26 |
| ermaozi | 0.273 | observe | 1 | 1.0 | 441 |
| tg-oneclickvpnkeys | 0.257 | observe | 1 | 1.0 | 61 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 5 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 5 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 13 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 9 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 13 | 连续死亡次数 >= 2 |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 5 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 5 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.917 | 155 | 14 | 169 |
| mheidari-all | 0.952 | 883 | 45 | 928 |
| Au1rxx-base64 | 0.976 | 324 | 8 | 332 |
| tg-oneclickvpnkeys | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |
| ermaozi-get_subscribe | 1.0 | 2 | 0 | 2 |
| tg-V2SayFree | 1.0 | 2 | 0 | 2 |
| zhangkai | 1.0 | 99 | 0 | 99 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 19109 | yes | 7.2 | 0 |
| SoliSpirit-all | 13358 | yes | 6.46 | 0 |
| Surfboard-tg-mixed | 7536 | yes | 6.01 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 5.53 | 0 |
| 10ium-ScrapeCategorize-Vless | 4835 | yes | 4.79 | 0 |
| mahdibland-V2RayAggregator | 4698 | yes | 4.12 | 0 |
| barry-far-vless | 4617 | yes | 4.53 | 0 |
| Surfboard-tg-vless | 4333 | yes | 5.02 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 4.34 | 0 |
| Au1rxx-base64 | 1992 | yes | 4.0 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 35 |
| 204 | 19 |
| speed | 11 |
| geo | 2 |
