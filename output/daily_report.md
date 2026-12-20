# AutoNodes 每日报告

生成时间：2026-12-20 12:43:01

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 83237 |
| 去重后节点数 | 29931 |
| TCP 可达数 | 3000 |
| 真测通过数 | 736 |
| verified 输出数 | 60 |
| global 输出数 | 300 |
| all 输出数 | 29931 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 34.6 |
| fetch | 8.8 |
| generate | 11.6 |
| geo | 1.4 |
| probe | 83.8 |
| real_test | 84.1 |
| tcp | 60.9 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 2 | 0 | 100.0% |
| hysteria2 | 12 | 11 | 1 | 91.7% |
| shadowsocks | 177 | 171 | 6 | 96.6% |
| trojan | 2 | 2 | 0 | 100.0% |
| vless | 582 | 550 | 32 | 94.5% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 28 |
| 204:ProxyError | 2 |
| geo:ProxyError | 2 |
| 204:TimeoutError | 2 |
| 204:ClientOSError | 2 |
| speed:ProxyError | 1 |
| speed:TimeoutError | 1 |
| speed:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 5264 |
| TimeoutError | 3086 |
| ConnectionRefusedError | 811 |
| OSError | 137 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 283 | 0.972 | 1995 |
| Surfboard-tg-mixed | 1.0 | prefer | 162 | 0.969 | 8465 |
| mheidari-all | 0.999 | prefer | 319 | 0.922 | 17146 |
| ermaozi | 0.496 | observe | 6 | 1.0 | 478 |
| SoliSpirit-all | 0.349 | observe | 3 | 0.667 | 13745 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ermaozi-get_subscribe | 0.27 | observe | 1 | 1.0 | 379 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4849 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3992 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.0 | disable-candidate | 0 | None | 8 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 6 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Hope_Net | 0.0 | 0 | None | 8 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| SoliSpirit-all | 0.667 | 2 | 1 | 3 |
| mheidari-all | 0.922 | 294 | 25 | 319 |
| Surfboard-tg-mixed | 0.969 | 157 | 5 | 162 |
| Au1rxx-base64 | 0.972 | 275 | 8 | 283 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 6 | 0 | 6 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17146 | yes | 5.09 | 0 |
| SoliSpirit-all | 13745 | yes | 4.63 | 0 |
| Surfboard-tg-mixed | 8465 | yes | 4.29 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.33 | 0 |
| barry-far-vless | 5228 | yes | 3.17 | 0 |
| Surfboard-tg-vless | 5023 | yes | 3.3 | 0 |
| 10ium-ScrapeCategorize-Vless | 4849 | yes | 3.49 | 0 |
| mahdibland-V2RayAggregator | 4562 | yes | 2.93 | 0 |
| MatinGhanbari-all-sub | 3992 | yes | 3.55 | 0 |
| Au1rxx-base64 | 1995 | yes | 2.8 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| real_ok_drop_50pct | real-test ok dropped from 1585 to 736 |

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 28 |
| 204 | 6 |
| speed | 3 |
| geo | 2 |
