# AutoNodes 每日报告

生成时间：2026-12-30 19:50:35

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/86 |
| 清理建议：禁用/降权 | 0/1 |
| 清理建议：优先/观察 | 1/84 |
| 原始节点数 | 77618 |
| 去重后节点数 | 27277 |
| TCP 可达数 | 3000 |
| 真测通过数 | 868 |
| verified 输出数 | 10 |
| global 输出数 | 300 |
| all 输出数 | 27277 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 28.3 |
| fetch | 8.4 |
| generate | 14.5 |
| geo | 1.6 |
| probe | 106.3 |
| real_test | 133.4 |
| tcp | 61.8 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 3 | 0 | 100.0% |
| http | 98 | 11 | 87 | 11.2% |
| hysteria2 | 4 | 4 | 0 | 100.0% |
| shadowsocks | 369 | 246 | 123 | 66.7% |
| socks | 2 | 0 | 2 | 0.0% |
| trojan | 2 | 1 | 1 | 50.0% |
| vless | 1023 | 603 | 420 | 58.9% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 556 |
| test_one_timeout:15.0s | 48 |
| 204:TimeoutError | 13 |
| 204:ProxyError | 6 |
| 204:ClientOSError | 4 |
| speed:TimeoutError | 4 |
| geo:ProxyError | 1 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 5280 |
| TimeoutError | 2870 |
| ConnectionRefusedError | 693 |
| OSError | 241 |
| SSRFBlocked | 2 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.787 | prefer | 339 | 0.708 | 1995 |
| mheidari-all | 0.665 | observe | 1025 | 0.585 | 17729 |
| Surfboard-tg-mixed | 0.527 | observe | 36 | 0.444 | 7669 |
| ermaozi-get_subscribe | 0.513 | observe | 11 | 0.727 | 589 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 9337 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 5009 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4603 |
| barry-far-vless | 0.255 | observe | 0 | None | 4791 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| zhangkai | 0.055 | downweight | 89 | 0.034 | 0 | 264 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 8 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 1 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-V2RayRootFree | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| downweight | zhangkai | 0.055 | 89 | 0.034 | 0 | 已测数量 >= 5 且评分偏低 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| zhangkai | 0.034 | 3 | 86 | 89 |
| Surfboard-tg-mixed | 0.444 | 16 | 20 | 36 |
| mheidari-all | 0.585 | 600 | 425 | 1025 |
| Au1rxx-base64 | 0.708 | 240 | 99 | 339 |
| ermaozi-get_subscribe | 0.727 | 8 | 3 | 11 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17729 | yes | 7.26 | 0 |
| SoliSpirit-all | 9337 | yes | 5.75 | 0 |
| Surfboard-tg-mixed | 7669 | yes | 5.13 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 6.2 | 0 |
| 10ium-ScrapeCategorize-Vless | 5009 | yes | 4.49 | 0 |
| barry-far-vless | 4791 | yes | 4.7 | 0 |
| Surfboard-tg-vless | 4603 | yes | 5.36 | 0 |
| mahdibland-V2RayAggregator | 4375 | yes | 3.14 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 4.78 | 0 |
| Au1rxx-base64 | 1995 | yes | 3.67 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| socks | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 560 |
| test_one_timeout | 48 |
| 204 | 23 |
| geo | 2 |
