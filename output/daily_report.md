# AutoNodes 每日报告

生成时间：2026-12-31 06:56:20

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/86 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 5/81 |
| 原始节点数 | 76621 |
| 去重后节点数 | 27143 |
| TCP 可达数 | 3000 |
| 真测通过数 | 2319 |
| verified 输出数 | 59 |
| global 输出数 | 300 |
| all 输出数 | 27143 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 21.5 |
| fetch | 4.4 |
| generate | 9.6 |
| geo | 1.4 |
| probe | 68.2 |
| real_test | 166.3 |
| tcp | 59.1 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 92 | 92 | 0 | 100.0% |
| shadowsocks | 1513 | 1480 | 33 | 97.8% |
| socks | 6 | 6 | 0 | 100.0% |
| trojan | 2 | 2 | 0 | 100.0% |
| vless | 760 | 739 | 21 | 97.2% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 38 |
| 204:ProxyError | 7 |
| 204:TimeoutError | 5 |
| 204:ClientOSError | 2 |
| speed:TimeoutError | 2 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 6715 |
| TimeoutError | 2357 |
| ConnectionRefusedError | 564 |
| OSError | 231 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 1607 | 0.974 | 17459 |
| Au1rxx-base64 | 1.0 | prefer | 618 | 0.981 | 1995 |
| Surfboard-tg-mixed | 1.0 | prefer | 49 | 1.0 | 7421 |
| zhangkai | 0.998 | prefer | 80 | 1.0 | 264 |
| ermaozi-get_subscribe | 0.876 | prefer | 17 | 1.0 | 527 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 5009 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 8846 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| ripaojiedian-freenode | 0.128 | observe | 1 | 0.0 | 0 | 22 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 8 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 1 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-V2RayRootFree | 0.175 | observe | 0 | None | 0 | 8 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ripaojiedian-freenode | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.974 | 1566 | 41 | 1607 |
| Au1rxx-base64 | 0.981 | 606 | 12 | 618 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 17 | 0 | 17 |
| Surfboard-tg-mixed | 1.0 | 49 | 0 | 49 |
| zhangkai | 1.0 | 80 | 0 | 80 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17459 | yes | 3.21 | 0 |
| SoliSpirit-all | 8846 | yes | 2.79 | 0 |
| Surfboard-tg-mixed | 7421 | yes | 2.64 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.68 | 0 |
| 10ium-ScrapeCategorize-Vless | 5009 | yes | 2.19 | 0 |
| barry-far-vless | 4791 | yes | 2.32 | 0 |
| Surfboard-tg-vless | 4608 | yes | 2.43 | 0 |
| mahdibland-V2RayAggregator | 4438 | yes | 1.34 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 2.22 | 0 |
| Au1rxx-base64 | 1995 | yes | 2.05 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 38 |
| 204 | 14 |
| speed | 2 |
