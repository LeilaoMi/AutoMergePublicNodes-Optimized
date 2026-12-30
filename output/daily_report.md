# AutoNodes 每日报告

生成时间：2026-12-30 06:56:47

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/86 |
| 清理建议：禁用/降权 | 1/2 |
| 清理建议：优先/观察 | 2/81 |
| 原始节点数 | 77593 |
| 去重后节点数 | 27108 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1470 |
| verified 输出数 | 15 |
| global 输出数 | 300 |
| all 输出数 | 27108 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 20.6 |
| fetch | 8.1 |
| generate | 14.3 |
| geo | 1.5 |
| probe | 97.9 |
| real_test | 161.2 |
| tcp | 61.4 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 93 | 7 | 86 | 7.5% |
| hysteria2 | 9 | 6 | 3 | 66.7% |
| shadowsocks | 1897 | 1157 | 740 | 61.0% |
| socks | 5 | 0 | 5 | 0.0% |
| trojan | 2 | 1 | 1 | 50.0% |
| vless | 433 | 299 | 134 | 69.1% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 891 |
| test_one_timeout:15.0s | 59 |
| speed:TimeoutError | 10 |
| 204:ProxyError | 2 |
| 204:ClientOSError | 2 |
| latency-too-low:19.4ms | 1 |
| 204:TimeoutError | 1 |
| geo:TimeoutError | 1 |
| geo:ClientOSError | 1 |
| speed:ClientPayloadError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 5709 |
| TimeoutError | 2709 |
| ConnectionRefusedError | 678 |
| OSError | 237 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.738 | prefer | 639 | 0.659 | 1995 |
| mheidari-all | 0.711 | prefer | 1224 | 0.631 | 17383 |
| Surfboard-tg-mixed | 0.656 | observe | 456 | 0.577 | 7830 |
| ripaojiedian-freenode | 0.386 | observe | 7 | 0.714 | 16 |
| ermaozi-get_subscribe | 0.267 | observe | 8 | 0.375 | 571 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4905 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 9432 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4684 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-proxy_kafee | 0.0 | disable-candidate | 0 | None | 2 | 0 |
| tg-LonUp_M | 0.064 | downweight | 9 | 0.0 | 0 | 139 |
| zhangkai | 0.085 | downweight | 92 | 0.065 | 0 | 264 |
| Pawdroid | 0.128 | observe | 1 | 0.0 | 0 | 8 |
| tg-V2SayFree | 0.129 | observe | 1 | 0.0 | 0 | 26 |
| peasoft-NoMoreWalls | 0.135 | observe | 1 | 0.0 | 0 | 185 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-proxy_kafee | 0.0 | 0 | None | 2 | 连续死亡次数 >= 2 |
| downweight | tg-LonUp_M | 0.064 | 9 | 0.0 | 0 | 已测数量 >= 5 且评分偏低 |
| downweight | zhangkai | 0.085 | 92 | 0.065 | 0 | 已测数量 >= 5 且评分偏低 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| peasoft-NoMoreWalls | 0.0 | 0 | 1 | 1 |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 1 | 1 |
| Pawdroid | 0.0 | 0 | 1 | 1 |
| tg-V2SayFree | 0.0 | 0 | 1 | 1 |
| tg-LonUp_M | 0.0 | 0 | 9 | 9 |
| zhangkai | 0.065 | 6 | 86 | 92 |
| ermaozi-get_subscribe | 0.375 | 3 | 5 | 8 |
| Surfboard-tg-mixed | 0.577 | 263 | 193 | 456 |
| mheidari-all | 0.631 | 772 | 452 | 1224 |
| Au1rxx-base64 | 0.659 | 421 | 218 | 639 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17383 | yes | 6.97 | 0 |
| SoliSpirit-all | 9432 | yes | 5.88 | 0 |
| Surfboard-tg-mixed | 7830 | yes | 4.79 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 5.52 | 0 |
| 10ium-ScrapeCategorize-Vless | 4905 | yes | 4.54 | 0 |
| barry-far-vless | 4875 | yes | 6.35 | 0 |
| Surfboard-tg-vless | 4684 | yes | 6.09 | 0 |
| mahdibland-V2RayAggregator | 4375 | yes | 0.61 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 4.28 | 0 |
| Au1rxx-base64 | 1995 | yes | 0.67 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| http | 0.075 |
| socks | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 902 |
| test_one_timeout | 59 |
| 204 | 5 |
| geo | 2 |
| latency-too-low | 1 |
