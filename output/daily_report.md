# AutoNodes 每日报告

生成时间：2026-12-19 21:34:29

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 81486 |
| 去重后节点数 | 29064 |
| TCP 可达数 | 3000 |
| 真测通过数 | 886 |
| verified 输出数 | 88 |
| global 输出数 | 300 |
| all 输出数 | 29064 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 25.3 |
| fetch | 6.1 |
| generate | 9.3 |
| geo | 1.5 |
| probe | 70.3 |
| real_test | 94.6 |
| tcp | 61.6 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 12 | 12 | 0 | 100.0% |
| shadowsocks | 314 | 305 | 9 | 97.1% |
| socks | 1 | 1 | 0 | 100.0% |
| vless | 619 | 568 | 51 | 91.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 42 |
| speed:TimeoutError | 8 |
| 204:TimeoutError | 5 |
| speed:ClientOSError | 2 |
| 204:ProxyError | 1 |
| 204:ClientOSError | 1 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 5741 |
| TimeoutError | 3136 |
| ConnectionRefusedError | 791 |
| OSError | 96 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 396 | 0.975 | 1995 |
| Surfboard-tg-mixed | 1.0 | prefer | 202 | 0.941 | 8363 |
| mheidari-all | 0.968 | prefer | 346 | 0.89 | 15899 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4778 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3996 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 13567 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4988 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.0 | disable-candidate | 0 | None | 6 | 0 |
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
| disable | tg-Hope_Net | 0.0 | 0 | None | 6 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.89 | 308 | 38 | 346 |
| Surfboard-tg-mixed | 0.941 | 190 | 12 | 202 |
| Au1rxx-base64 | 0.975 | 386 | 10 | 396 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15899 | yes | 3.9 | 0 |
| SoliSpirit-all | 13567 | yes | 3.07 | 0 |
| Surfboard-tg-mixed | 8363 | yes | 2.76 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.16 | 0 |
| barry-far-vless | 5190 | yes | 2.3 | 0 |
| Surfboard-tg-vless | 4988 | yes | 2.63 | 0 |
| 10ium-ScrapeCategorize-Vless | 4778 | yes | 2.43 | 0 |
| mahdibland-V2RayAggregator | 4601 | yes | 2.14 | 0 |
| MatinGhanbari-all-sub | 3996 | yes | 2.47 | 0 |
| Au1rxx-base64 | 1995 | yes | 1.37 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 42 |
| speed | 10 |
| 204 | 7 |
| geo | 1 |
