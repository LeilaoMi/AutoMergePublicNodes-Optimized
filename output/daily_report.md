# AutoNodes 每日报告

生成时间：2026-12-20 05:23:52

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 82060 |
| 去重后节点数 | 29272 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1585 |
| verified 输出数 | 80 |
| global 输出数 | 300 |
| all 输出数 | 29272 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 26.1 |
| fetch | 8.2 |
| generate | 10.3 |
| geo | 1.4 |
| probe | 73.7 |
| real_test | 129.3 |
| tcp | 58.4 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 7 | 7 | 0 | 100.0% |
| shadowsocks | 1198 | 1137 | 61 | 94.9% |
| socks | 1 | 1 | 0 | 100.0% |
| vless | 459 | 440 | 19 | 95.9% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 52 |
| speed:TimeoutError | 13 |
| 204:ProxyError | 7 |
| 204:ClientOSError | 4 |
| speed:ClientOSError | 2 |
| speed:ClientPayloadError | 1 |
| speed:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4117 |
| TimeoutError | 3352 |
| ConnectionRefusedError | 874 |
| OSError | 235 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 1.0 | prefer | 626 | 0.95 | 8465 |
| mheidari-all | 1.0 | prefer | 566 | 0.943 | 16022 |
| Au1rxx-base64 | 1.0 | prefer | 470 | 0.964 | 1994 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| tg-LonUp_M | 0.261 | observe | 1 | 1.0 | 157 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4778 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1994 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3995 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 13626 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5023 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.0 | disable-candidate | 0 | None | 7 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 6 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Hope_Net | 0.0 | 0 | None | 7 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.943 | 534 | 32 | 566 |
| Surfboard-tg-mixed | 0.95 | 595 | 31 | 626 |
| Au1rxx-base64 | 0.964 | 453 | 17 | 470 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16022 | yes | 3.83 | 0 |
| SoliSpirit-all | 13626 | yes | 2.66 | 0 |
| Surfboard-tg-mixed | 8465 | yes | 3.45 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.11 | 0 |
| barry-far-vless | 5223 | yes | 2.77 | 0 |
| Surfboard-tg-vless | 5023 | yes | 2.42 | 0 |
| 10ium-ScrapeCategorize-Vless | 4778 | yes | 2.31 | 0 |
| mahdibland-V2RayAggregator | 4562 | yes | 2.14 | 0 |
| MatinGhanbari-all-sub | 3995 | yes | 2.8 | 0 |
| Au1rxx-base64 | 1994 | yes | 0.26 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 52 |
| speed | 17 |
| 204 | 11 |
