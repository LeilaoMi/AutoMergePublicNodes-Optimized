# AutoNodes 每日报告

生成时间：2026-12-24 14:16:38

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 82392 |
| 去重后节点数 | 29532 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1304 |
| verified 输出数 | 8 |
| global 输出数 | 300 |
| all 输出数 | 29532 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 34.8 |
| fetch | 5.6 |
| generate | 10.0 |
| geo | 25.3 |
| probe | 73.1 |
| real_test | 128.2 |
| tcp | 53.7 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 1 | 1 | 50.0% |
| hysteria2 | 11 | 9 | 2 | 81.8% |
| shadowsocks | 395 | 388 | 7 | 98.2% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 2 | 2 | 0 | 100.0% |
| vless | 955 | 903 | 52 | 94.6% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 38 |
| speed:TimeoutError | 7 |
| 204:ProxyError | 6 |
| 204:TimeoutError | 5 |
| speed:ProxyError | 2 |
| geo:ProxyError | 2 |
| speed:ClientOSError | 2 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3968 |
| TimeoutError | 2991 |
| ConnectionRefusedError | 822 |
| OSError | 366 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 945 | 0.948 | 17903 |
| Au1rxx-base64 | 1.0 | prefer | 288 | 0.99 | 1995 |
| Surfboard-tg-mixed | 1.0 | prefer | 126 | 0.929 | 7588 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| ermaozi | 0.272 | observe | 1 | 1.0 | 425 |
| ermaozi-get_subscribe | 0.27 | observe | 1 | 1.0 | 380 |
| tg-LonUp_M | 0.261 | observe | 1 | 1.0 | 141 |
| tg-V2SayFree | 0.256 | observe | 1 | 1.0 | 26 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4835 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 3 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 3 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 11 | 0 |
| tg-oneclickvpnkeys | 0.13 | observe | 1 | 0.0 | 0 | 61 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 7 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 11 | 连续死亡次数 >= 2 |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 3 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 3 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-oneclickvpnkeys | 0.0 | 0 | 1 | 1 |
| Surfboard-tg-mixed | 0.929 | 117 | 9 | 126 |
| mheidari-all | 0.948 | 896 | 49 | 945 |
| Au1rxx-base64 | 0.99 | 285 | 3 | 288 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |
| tg-V2SayFree | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17903 | yes | 4.31 | 0 |
| SoliSpirit-all | 14314 | yes | 3.94 | 0 |
| Surfboard-tg-mixed | 7588 | yes | 3.65 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.43 | 0 |
| 10ium-ScrapeCategorize-Vless | 4835 | yes | 2.83 | 0 |
| mahdibland-V2RayAggregator | 4695 | yes | 2.41 | 0 |
| barry-far-vless | 4555 | yes | 2.56 | 0 |
| Surfboard-tg-vless | 4357 | yes | 2.95 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 2.62 | 0 |
| Au1rxx-base64 | 1995 | yes | 0.21 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 38 |
| 204 | 11 |
| speed | 11 |
| geo | 2 |
