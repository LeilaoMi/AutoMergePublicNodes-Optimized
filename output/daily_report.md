# AutoNodes 每日报告

生成时间：2026-12-29 20:16:10

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/86 |
| 清理建议：禁用/降权 | 0/2 |
| 清理建议：优先/观察 | 1/83 |
| 原始节点数 | 77818 |
| 去重后节点数 | 26792 |
| TCP 可达数 | 3000 |
| 真测通过数 | 744 |
| verified 输出数 | 11 |
| global 输出数 | 300 |
| all 输出数 | 26792 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 25.6 |
| fetch | 8.5 |
| generate | 15.0 |
| geo | 1.5 |
| probe | 102.4 |
| real_test | 122.4 |
| tcp | 54.6 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 83 | 4 | 79 | 4.8% |
| hysteria2 | 5 | 4 | 1 | 80.0% |
| shadowsocks | 359 | 216 | 143 | 60.2% |
| socks | 3 | 1 | 2 | 33.3% |
| trojan | 1 | 0 | 1 | 0.0% |
| vless | 1010 | 519 | 491 | 51.4% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 639 |
| test_one_timeout:15.0s | 53 |
| 204:ProxyError | 12 |
| 204:TimeoutError | 8 |
| speed:ClientOSError | 1 |
| geo:ProxyError | 1 |
| 204:ClientOSError | 1 |
| speed:ProxyError | 1 |
| latency-too-low:25.5ms | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3613 |
| TimeoutError | 3121 |
| ConnectionRefusedError | 775 |
| OSError | 249 |
| SSRFBlocked | 5 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.716 | prefer | 152 | 0.638 | 1995 |
| mheidari-all | 0.611 | observe | 928 | 0.531 | 17266 |
| Surfboard-tg-mixed | 0.583 | observe | 294 | 0.503 | 7866 |
| 10ium-ScrapeCategorize-Vless | 0.335 | observe | 1 | 1.0 | 4905 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 9570 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4709 |
| barry-far-vless | 0.255 | observe | 0 | None | 4942 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-proxy_kafee | 0.025 | observe | 0 | None | 1 | 0 |
| zhangkai | 0.061 | downweight | 78 | 0.038 | 0 | 264 |
| ermaozi-get_subscribe | 0.152 | downweight | 7 | 0.143 | 0 | 596 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 5 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| downweight | zhangkai | 0.061 | 78 | 0.038 | 0 | 已测数量 >= 5 且评分偏低 |
| downweight | ermaozi-get_subscribe | 0.152 | 7 | 0.143 | 0 | 已测数量 >= 5 且评分偏低 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| zhangkai | 0.038 | 3 | 75 | 78 |
| ermaozi-get_subscribe | 0.143 | 1 | 6 | 7 |
| Surfboard-tg-mixed | 0.503 | 148 | 146 | 294 |
| mheidari-all | 0.531 | 493 | 435 | 928 |
| Au1rxx-base64 | 0.638 | 97 | 55 | 152 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| 10ium-ScrapeCategorize-Vless | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17266 | yes | 7.3 | 0 |
| SoliSpirit-all | 9570 | yes | 5.83 | 0 |
| Surfboard-tg-mixed | 7866 | yes | 4.91 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 6.62 | 0 |
| barry-far-vless | 4942 | yes | 5.39 | 0 |
| 10ium-ScrapeCategorize-Vless | 4905 | yes | 3.13 | 0 |
| Surfboard-tg-vless | 4709 | yes | 5.18 | 0 |
| mahdibland-V2RayAggregator | 4244 | yes | 4.29 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 2.5 | 0 |
| Au1rxx-base64 | 1995 | yes | 2.83 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| http | 0.048 |
| trojan | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 641 |
| test_one_timeout | 53 |
| 204 | 21 |
| geo | 1 |
| latency-too-low | 1 |
