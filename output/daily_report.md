# AutoNodes 每日报告

生成时间：2026-12-26 22:08:49

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 75725 |
| 去重后节点数 | 26134 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1447 |
| verified 输出数 | 3 |
| global 输出数 | 300 |
| all 输出数 | 26134 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 21.3 |
| fetch | 4.6 |
| generate | 8.8 |
| geo | 1.4 |
| probe | 73.0 |
| real_test | 130.0 |
| tcp | 58.8 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 1 | 1 | 0 | 100.0% |
| hysteria2 | 9 | 8 | 1 | 88.9% |
| shadowsocks | 440 | 428 | 12 | 97.3% |
| socks | 1 | 1 | 0 | 100.0% |
| vless | 1095 | 1009 | 86 | 92.1% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 48 |
| 204:TimeoutError | 27 |
| speed:ClientOSError | 7 |
| 204:ProxyError | 6 |
| geo:TimeoutError | 4 |
| 204:ClientOSError | 3 |
| speed:TimeoutError | 2 |
| speed:ProxyError | 1 |
| geo:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4437 |
| TimeoutError | 2901 |
| ConnectionRefusedError | 733 |
| OSError | 242 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 1088 | 0.926 | 16508 |
| Au1rxx-base64 | 1.0 | prefer | 332 | 0.952 | 1994 |
| Surfboard-tg-mixed | 1.0 | prefer | 122 | 0.984 | 7499 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| ermaozi | 0.28 | observe | 1 | 1.0 | 619 |
| tg-V2SayFree | 0.256 | observe | 1 | 1.0 | 26 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4819 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1994 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 9 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 9 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 17 | 0 |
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
| disable | tg-golestan_vpn | 0.0 | 0 | None | 17 | 连续死亡次数 >= 2 |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 9 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 9 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.926 | 1007 | 81 | 1088 |
| Au1rxx-base64 | 0.952 | 316 | 16 | 332 |
| Surfboard-tg-mixed | 0.984 | 120 | 2 | 122 |
| ermaozi | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| tg-V2SayFree | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16508 | yes | 3.24 | 0 |
| SoliSpirit-all | 8837 | yes | 2.9 | 0 |
| Surfboard-tg-mixed | 7499 | yes | 2.65 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.97 | 0 |
| 10ium-ScrapeCategorize-Vless | 4819 | yes | 2.44 | 0 |
| barry-far-vless | 4640 | yes | 2.28 | 0 |
| Surfboard-tg-vless | 4396 | yes | 2.74 | 0 |
| mahdibland-V2RayAggregator | 4288 | yes | 2.48 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 2.32 | 0 |
| Au1rxx-base64 | 1994 | yes | 1.11 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 48 |
| 204 | 36 |
| speed | 10 |
| geo | 5 |
