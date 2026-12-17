# AutoNodes 每日报告

生成时间：2026-12-17 22:21:31

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 79993 |
| 去重后节点数 | 28402 |
| TCP 可达数 | 3000 |
| 真测通过数 | 878 |
| verified 输出数 | 91 |
| global 输出数 | 300 |
| all 输出数 | 28402 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 25.4 |
| fetch | 8.2 |
| generate | 15.0 |
| geo | 1.6 |
| probe | 105.4 |
| real_test | 98.6 |
| tcp | 59.9 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 10 | 9 | 1 | 90.0% |
| shadowsocks | 787 | 715 | 72 | 90.9% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 20 | 20 | 0 | 100.0% |
| vless | 147 | 133 | 14 | 90.5% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 59 |
| cn-block:TimeoutError | 7 |
| speed:TimeoutError | 7 |
| 204:ProxyError | 4 |
| 204:TimeoutError | 3 |
| 204:ClientOSError | 3 |
| cn-block:ClientOSError | 2 |
| speed:ClientOSError | 1 |
| cn-block:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4832 |
| TimeoutError | 3363 |
| ConnectionRefusedError | 872 |
| OSError | 128 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 432 | 0.958 | 1950 |
| mheidari-all | 0.956 | prefer | 248 | 0.879 | 15346 |
| Surfboard-tg-mixed | 0.939 | prefer | 282 | 0.862 | 8208 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| tg-LonUp_M | 0.26 | observe | 1 | 1.0 | 132 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4675 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12826 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5081 |
| barry-far-vless | 0.255 | observe | 0 | None | 5287 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.025 | observe | 0 | None | 1 | 0 |
| tg-proxy_kafee | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 12 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.862 | 243 | 39 | 282 |
| mheidari-all | 0.879 | 218 | 30 | 248 |
| Au1rxx-base64 | 0.958 | 414 | 18 | 432 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15346 | yes | 5.89 | 0 |
| SoliSpirit-all | 12826 | yes | 6.27 | 0 |
| Surfboard-tg-mixed | 8208 | yes | 5.11 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 4.59 | 0 |
| barry-far-vless | 5287 | yes | 2.76 | 0 |
| Surfboard-tg-vless | 5081 | yes | 5.31 | 0 |
| 10ium-ScrapeCategorize-Vless | 4675 | yes | 3.12 | 0 |
| mahdibland-V2RayAggregator | 4595 | yes | 2.53 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 4.79 | 0 |
| Au1rxx-base64 | 1950 | yes | 1.92 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 59 |
| 204 | 10 |
| cn-block | 10 |
| speed | 8 |
