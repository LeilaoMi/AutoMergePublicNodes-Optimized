# AutoNodes 每日报告

生成时间：2026-12-18 22:17:26

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 80110 |
| 去重后节点数 | 28842 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1370 |
| verified 输出数 | 109 |
| global 输出数 | 300 |
| all 输出数 | 28842 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 23.8 |
| fetch | 8.2 |
| generate | 12.6 |
| geo | 1.6 |
| probe | 88.7 |
| real_test | 117.3 |
| tcp | 58.7 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 14 | 13 | 1 | 92.9% |
| shadowsocks | 1054 | 992 | 62 | 94.1% |
| socks | 1 | 1 | 0 | 100.0% |
| vless | 381 | 364 | 17 | 95.5% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 57 |
| 204:ProxyError | 8 |
| speed:TimeoutError | 5 |
| speed:ClientOSError | 3 |
| 204:TimeoutError | 2 |
| speed:ClientPayloadError | 1 |
| geo:TimeoutError | 1 |
| speed:ProxyError | 1 |
| 204:ClientOSError | 1 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4176 |
| TimeoutError | 3466 |
| ConnectionRefusedError | 899 |
| OSError | 244 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 529 | 0.975 | 1991 |
| mheidari-all | 1.0 | prefer | 463 | 0.933 | 15430 |
| Surfboard-tg-mixed | 0.999 | prefer | 456 | 0.921 | 8022 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4845 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1991 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 13267 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4863 |
| barry-far-vless | 0.255 | observe | 0 | None | 5070 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.0 | disable-candidate | 0 | None | 3 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 9 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Hope_Net | 0.0 | 0 | None | 3 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.921 | 420 | 36 | 456 |
| mheidari-all | 0.933 | 432 | 31 | 463 |
| Au1rxx-base64 | 0.975 | 516 | 13 | 529 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15430 | yes | 5.84 | 0 |
| SoliSpirit-all | 13267 | yes | 5.38 | 0 |
| Surfboard-tg-mixed | 8022 | yes | 4.97 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.2 | 0 |
| barry-far-vless | 5070 | yes | 0.27 | 0 |
| Surfboard-tg-vless | 4863 | yes | 3.87 | 0 |
| 10ium-ScrapeCategorize-Vless | 4845 | yes | 2.72 | 0 |
| mahdibland-V2RayAggregator | 4571 | yes | 3.21 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 3.94 | 0 |
| Au1rxx-base64 | 1991 | yes | 4.76 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 57 |
| 204 | 11 |
| speed | 10 |
| geo | 2 |
