# AutoNodes 每日报告

生成时间：2026-12-28 07:03:10

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 0/86 |
| 原始节点数 | 71662 |
| 去重后节点数 | 23943 |
| TCP 可达数 | 3000 |
| 真测通过数 | 758 |
| verified 输出数 | 2 |
| global 输出数 | 300 |
| all 输出数 | 23943 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 34.6 |
| fetch | 5.1 |
| generate | 8.1 |
| geo | 25.3 |
| probe | 71.3 |
| real_test | 139.7 |
| tcp | 53.2 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 3 | 1 | 75.0% |
| http | 1 | 0 | 1 | 0.0% |
| hysteria2 | 11 | 7 | 4 | 63.6% |
| shadowsocks | 531 | 223 | 308 | 42.0% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 2 | 0 | 2 | 0.0% |
| vless | 1168 | 524 | 644 | 44.9% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 872 |
| test_one_timeout:15.0s | 40 |
| 204:TimeoutError | 26 |
| 204:ProxyError | 14 |
| speed:TimeoutError | 2 |
| geo:ProxyError | 2 |
| speed:ClientOSError | 2 |
| 204:ClientOSError | 1 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3870 |
| TimeoutError | 2796 |
| ConnectionRefusedError | 772 |
| OSError | 374 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.559 | observe | 612 | 0.479 | 1995 |
| mahdibland-V2RayAggregator | 0.535 | observe | 9 | 0.778 | 1702 |
| mheidari-all | 0.501 | observe | 1018 | 0.42 | 15409 |
| Surfboard-tg-mixed | 0.444 | observe | 75 | 0.36 | 7460 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ermaozi-get_subscribe | 0.279 | observe | 1 | 1.0 | 600 |
| ripaojiedian-freenode | 0.256 | observe | 1 | 1.0 | 23 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4893 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3997 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| chromego_merge | 0.0 | disable-candidate | 0 | None | 2 | 0 |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 13 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 13 | 0 |
| ermaozi | 0.153 | observe | 1 | 0.0 | 0 | 646 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 11 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 13 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 13 | 连续死亡次数 >= 2 |
| disable | chromego_merge | 0.0 | 0 | None | 2 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi | 0.0 | 0 | 1 | 1 |
| Surfboard-tg-mixed | 0.36 | 27 | 48 | 75 |
| mheidari-all | 0.42 | 428 | 590 | 1018 |
| Au1rxx-base64 | 0.479 | 293 | 319 | 612 |
| mahdibland-V2RayAggregator | 0.778 | 7 | 2 | 9 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ripaojiedian-freenode | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15409 | yes | 4.2 | 0 |
| SoliSpirit-all | 8676 | yes | 3.2 | 0 |
| Surfboard-tg-mixed | 7460 | yes | 3.84 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.34 | 0 |
| 10ium-ScrapeCategorize-Vless | 4893 | yes | 2.75 | 0 |
| barry-far-vless | 4663 | yes | 2.87 | 0 |
| Surfboard-tg-vless | 4476 | yes | 3.03 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 2.5 | 0 |
| Au1rxx-base64 | 1995 | yes | 2.3 | 0 |
| Au1rxx-clash | 1995 | yes | 1.32 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| trojan | 0.0 |
| http | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 876 |
| 204 | 41 |
| test_one_timeout | 40 |
| geo | 3 |
