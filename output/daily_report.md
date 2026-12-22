# AutoNodes 每日报告

生成时间：2026-12-22 23:24:15

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/89 |
| 清理建议：禁用/降权 | 2/0 |
| 清理建议：优先/观察 | 4/83 |
| 原始节点数 | 82833 |
| 去重后节点数 | 29739 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1371 |
| verified 输出数 | 5 |
| global 输出数 | 300 |
| all 输出数 | 29739 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 34.0 |
| fetch | 5.5 |
| generate | 10.1 |
| geo | 1.5 |
| probe | 78.8 |
| real_test | 129.3 |
| tcp | 62.5 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 2 | 1 | 66.7% |
| hysteria2 | 6 | 6 | 0 | 100.0% |
| shadowsocks | 612 | 590 | 22 | 96.4% |
| socks | 1 | 0 | 1 | 0.0% |
| trojan | 4 | 4 | 0 | 100.0% |
| vless | 821 | 769 | 52 | 93.7% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 37 |
| speed:TimeoutError | 24 |
| 204:TimeoutError | 5 |
| 204:ProxyError | 3 |
| speed:ClientOSError | 3 |
| geo:ProxyError | 2 |
| 204:ClientOSError | 1 |
| speed:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 6269 |
| TimeoutError | 2960 |
| ConnectionRefusedError | 736 |
| OSError | 135 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 550 | 0.971 | 1995 |
| mheidari-all | 1.0 | prefer | 523 | 0.941 | 16610 |
| Surfboard-tg-mixed | 1.0 | prefer | 346 | 0.931 | 7920 |
| Surfboard-tg-vless | 0.926 | prefer | 24 | 0.875 | 4564 |
| ermaozi-get_subscribe | 0.286 | observe | 3 | 0.667 | 445 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4860 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3993 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 14162 |
| barry-far-vless | 0.255 | observe | 0 | None | 4809 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| chromego_merge | 0.0 | disable-candidate | 0 | None | 2 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 6 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 5 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 6 | 连续死亡次数 >= 2 |
| disable | chromego_merge | 0.0 | 0 | None | 2 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 1 | 1 |
| ermaozi-get_subscribe | 0.667 | 2 | 1 | 3 |
| Surfboard-tg-vless | 0.875 | 21 | 3 | 24 |
| Surfboard-tg-mixed | 0.931 | 322 | 24 | 346 |
| mheidari-all | 0.941 | 492 | 31 | 523 |
| Au1rxx-base64 | 0.971 | 534 | 16 | 550 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16610 | yes | 4.15 | 0 |
| SoliSpirit-all | 14162 | yes | 3.86 | 0 |
| Surfboard-tg-mixed | 7920 | yes | 3.52 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.65 | 0 |
| 10ium-ScrapeCategorize-Vless | 4860 | yes | 3.38 | 0 |
| barry-far-vless | 4809 | yes | 3.01 | 0 |
| mahdibland-V2RayAggregator | 4632 | yes | 1.47 | 0 |
| Surfboard-tg-vless | 4564 | yes | 3.16 | 0 |
| MatinGhanbari-all-sub | 3993 | yes | 3.06 | 0 |
| Au1rxx-base64 | 1995 | yes | 1.42 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| verified_drop_50pct | verified output dropped from 80 to 5 |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| socks | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 37 |
| speed | 28 |
| 204 | 9 |
| geo | 2 |
