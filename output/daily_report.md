# AutoNodes 每日报告

生成时间：2026-12-20 21:52:20

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 82366 |
| 去重后节点数 | 29524 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1606 |
| verified 输出数 | 80 |
| global 输出数 | 300 |
| all 输出数 | 29524 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 27.2 |
| fetch | 6.4 |
| generate | 12.8 |
| geo | 1.5 |
| probe | 84.1 |
| real_test | 131.9 |
| tcp | 58.0 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| hysteria2 | 14 | 14 | 0 | 100.0% |
| shadowsocks | 1253 | 1193 | 60 | 95.2% |
| vless | 420 | 398 | 22 | 94.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 60 |
| speed:TimeoutError | 11 |
| 204:ClientOSError | 4 |
| speed:ClientOSError | 2 |
| 204:ProxyError | 2 |
| 204:TimeoutError | 1 |
| geo:ClientOSError | 1 |
| speed:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4184 |
| TimeoutError | 3471 |
| ConnectionRefusedError | 921 |
| OSError | 239 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 619 | 0.942 | 16446 |
| Surfboard-tg-mixed | 1.0 | prefer | 567 | 0.961 | 8407 |
| Au1rxx-base64 | 1.0 | prefer | 493 | 0.955 | 1994 |
| SoliSpirit-all | 0.519 | observe | 5 | 1.0 | 13889 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ermaozi-get_subscribe | 0.27 | observe | 1 | 1.0 | 379 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4849 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1994 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3991 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4905 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.025 | observe | 0 | None | 1 | 0 |
| tg-LonUp_M | 0.109 | observe | 2 | 0.0 | 0 | 123 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 6 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.0 | 0 | 2 | 2 |
| mheidari-all | 0.942 | 583 | 36 | 619 |
| Au1rxx-base64 | 0.955 | 471 | 22 | 493 |
| Surfboard-tg-mixed | 0.961 | 545 | 22 | 567 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| SoliSpirit-all | 1.0 | 5 | 0 | 5 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16446 | yes | 5.73 | 0 |
| SoliSpirit-all | 13889 | yes | 5.25 | 0 |
| Surfboard-tg-mixed | 8407 | yes | 4.22 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 4.01 | 0 |
| barry-far-vless | 5107 | yes | 3.44 | 0 |
| Surfboard-tg-vless | 4905 | yes | 3.93 | 0 |
| 10ium-ScrapeCategorize-Vless | 4849 | yes | 3.72 | 0 |
| mahdibland-V2RayAggregator | 4582 | yes | 3.22 | 0 |
| MatinGhanbari-all-sub | 3991 | yes | 4.0 | 0 |
| Au1rxx-base64 | 1994 | yes | 1.54 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 60 |
| speed | 14 |
| 204 | 7 |
| geo | 1 |
