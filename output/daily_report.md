# AutoNodes 每日报告

生成时间：2026-12-24 23:12:07

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 5/81 |
| 原始节点数 | 81648 |
| 去重后节点数 | 29690 |
| TCP 可达数 | 3000 |
| 真测通过数 | 2146 |
| verified 输出数 | 4 |
| global 输出数 | 300 |
| all 输出数 | 29690 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 28.8 |
| fetch | 6.1 |
| generate | 12.4 |
| geo | 1.6 |
| probe | 83.9 |
| real_test | 177.3 |
| tcp | 58.0 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 2 | 0 | 100.0% |
| http | 1 | 1 | 0 | 100.0% |
| hysteria2 | 4 | 3 | 1 | 75.0% |
| shadowsocks | 1508 | 1450 | 58 | 96.2% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 8 | 8 | 0 | 100.0% |
| vless | 706 | 681 | 25 | 96.5% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 62 |
| speed:TimeoutError | 16 |
| 204:ProxyError | 3 |
| 204:TimeoutError | 2 |
| 204:ProxyConnectionError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4401 |
| TimeoutError | 2994 |
| ConnectionRefusedError | 764 |
| OSError | 242 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 1074 | 0.953 | 17774 |
| Au1rxx-base64 | 1.0 | prefer | 568 | 0.982 | 1994 |
| Surfboard-tg-mixed | 1.0 | prefer | 383 | 0.953 | 7674 |
| Au1rxx-clash | 1.0 | prefer | 163 | 0.963 | 1992 |
| Surfboard-tg-vless | 1.0 | prefer | 28 | 1.0 | 4357 |
| SoliSpirit-all | 0.48 | observe | 4 | 1.0 | 13428 |
| tg-LonUp_M | 0.445 | observe | 5 | 1.0 | 147 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| ermaozi | 0.27 | observe | 1 | 1.0 | 386 |
| ermaozi-get_subscribe | 0.27 | observe | 1 | 1.0 | 380 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 4 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 4 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 12 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 7 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 12 | 连续死亡次数 >= 2 |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 4 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 4 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.953 | 365 | 18 | 383 |
| mheidari-all | 0.953 | 1024 | 50 | 1074 |
| Au1rxx-clash | 0.963 | 157 | 6 | 163 |
| Au1rxx-base64 | 0.982 | 558 | 10 | 568 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| tg-oneclickvpnkeys | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |
| SoliSpirit-all | 1.0 | 4 | 0 | 4 |
| tg-LonUp_M | 1.0 | 5 | 0 | 5 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17774 | yes | 3.51 | 0 |
| SoliSpirit-all | 13428 | yes | 3.03 | 0 |
| Surfboard-tg-mixed | 7674 | yes | 2.07 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.4 | 0 |
| 10ium-ScrapeCategorize-Vless | 4835 | yes | 3.75 | 0 |
| mahdibland-V2RayAggregator | 4688 | yes | 1.73 | 0 |
| barry-far-vless | 4629 | yes | 1.88 | 0 |
| Surfboard-tg-vless | 4357 | yes | 5.31 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 2.13 | 0 |
| Au1rxx-clash | 1993 | yes | 5.09 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 62 |
| speed | 16 |
| 204 | 6 |
