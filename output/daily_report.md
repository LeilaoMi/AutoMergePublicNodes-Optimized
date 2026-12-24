# AutoNodes 每日报告

生成时间：2026-12-24 06:30:40

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 81398 |
| 去重后节点数 | 29006 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1907 |
| verified 输出数 | 7 |
| global 输出数 | 300 |
| all 输出数 | 29006 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 35.4 |
| fetch | 6.4 |
| generate | 9.3 |
| geo | 26.1 |
| probe | 71.2 |
| real_test | 167.1 |
| tcp | 54.4 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 2 | 0 | 100.0% |
| http | 1 | 0 | 1 | 0.0% |
| hysteria2 | 12 | 11 | 1 | 91.7% |
| shadowsocks | 1520 | 1460 | 60 | 96.1% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 5 | 5 | 0 | 100.0% |
| vless | 442 | 427 | 15 | 96.6% |
| vmess | 1 | 1 | 0 | 100.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 55 |
| speed:TimeoutError | 9 |
| 204:ProxyError | 4 |
| 204:ClientOSError | 4 |
| 204:TimeoutError | 2 |
| speed:ClientOSError | 2 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3356 |
| TimeoutError | 3139 |
| ConnectionRefusedError | 876 |
| OSError | 365 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 807 | 0.964 | 17282 |
| Surfboard-tg-mixed | 1.0 | prefer | 641 | 0.953 | 7588 |
| Au1rxx-base64 | 1.0 | prefer | 529 | 0.968 | 1994 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 14363 |
| tg-LonUp_M | 0.261 | observe | 1 | 1.0 | 139 |
| tg-V2SayFree | 0.256 | observe | 1 | 1.0 | 26 |
| tg-oneclickvpnkeys | 0.256 | observe | 1 | 1.0 | 32 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4834 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1994 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 2 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 2 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 10 | 0 |
| ermaozi | 0.143 | observe | 1 | 0.0 | 0 | 386 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 11 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 10 | 连续死亡次数 >= 2 |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 2 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 2 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi | 0.0 | 0 | 1 | 1 |
| Surfboard-tg-mixed | 0.953 | 611 | 30 | 641 |
| mheidari-all | 0.964 | 778 | 29 | 807 |
| Au1rxx-base64 | 0.968 | 512 | 17 | 529 |
| tg-oneclickvpnkeys | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| tg-V2SayFree | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17282 | yes | 4.26 | 0 |
| SoliSpirit-all | 14363 | yes | 3.82 | 0 |
| Surfboard-tg-mixed | 7588 | yes | 3.57 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.22 | 0 |
| 10ium-ScrapeCategorize-Vless | 4834 | yes | 2.68 | 0 |
| mahdibland-V2RayAggregator | 4659 | yes | 2.27 | 0 |
| barry-far-vless | 4541 | yes | 2.52 | 0 |
| Surfboard-tg-vless | 4357 | yes | 2.85 | 0 |
| MatinGhanbari-all-sub | 3995 | yes | 2.73 | 0 |
| Au1rxx-base64 | 1994 | yes | 1.12 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| http | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 55 |
| speed | 11 |
| 204 | 10 |
| geo | 1 |
