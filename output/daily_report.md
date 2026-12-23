# AutoNodes 每日报告

生成时间：2026-12-23 06:22:30

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 88/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 4/84 |
| 原始节点数 | 83196 |
| 去重后节点数 | 29863 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1823 |
| verified 输出数 | 6 |
| global 输出数 | 300 |
| all 输出数 | 29863 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 33.6 |
| fetch | 5.4 |
| generate | 9.9 |
| geo | 1.4 |
| probe | 72.4 |
| real_test | 156.1 |
| tcp | 61.3 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 3 | 0 | 100.0% |
| http | 1 | 1 | 0 | 100.0% |
| hysteria2 | 11 | 10 | 1 | 90.9% |
| shadowsocks | 1412 | 1335 | 77 | 94.5% |
| socks | 6 | 6 | 0 | 100.0% |
| vless | 489 | 468 | 21 | 95.7% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 84 |
| speed:TimeoutError | 11 |
| 204:TimeoutError | 2 |
| speed:ClientPayloadError | 1 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 5435 |
| TimeoutError | 3188 |
| ConnectionRefusedError | 813 |
| OSError | 233 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 920 | 0.94 | 16899 |
| Au1rxx-base64 | 1.0 | prefer | 520 | 0.963 | 1997 |
| Surfboard-tg-mixed | 1.0 | prefer | 454 | 0.945 | 7673 |
| Surfboard-tg-vless | 0.935 | prefer | 17 | 1.0 | 4571 |
| ermaozi | 0.534 | observe | 7 | 1.0 | 512 |
| ermaozi-get_subscribe | 0.376 | observe | 3 | 1.0 | 462 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4860 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1997 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3993 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 7 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 7 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 6 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 7 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.94 | 865 | 55 | 920 |
| Surfboard-tg-mixed | 0.945 | 429 | 25 | 454 |
| Au1rxx-base64 | 0.963 | 501 | 19 | 520 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 3 | 0 | 3 |
| ermaozi | 1.0 | 7 | 0 | 7 |
| Surfboard-tg-vless | 1.0 | 17 | 0 | 17 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16899 | yes | 4.36 | 0 |
| SoliSpirit-all | 14268 | yes | 3.91 | 0 |
| Surfboard-tg-mixed | 7673 | yes | 3.11 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.22 | 0 |
| 10ium-ScrapeCategorize-Vless | 4860 | yes | 2.64 | 0 |
| mahdibland-V2RayAggregator | 4632 | yes | 2.69 | 0 |
| barry-far-vless | 4600 | yes | 2.49 | 0 |
| Surfboard-tg-vless | 4571 | yes | 2.96 | 0 |
| MatinGhanbari-all-sub | 3993 | yes | 2.79 | 0 |
| Au1rxx-base64 | 1997 | yes | 2.33 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 84 |
| speed | 12 |
| 204 | 2 |
| geo | 1 |
