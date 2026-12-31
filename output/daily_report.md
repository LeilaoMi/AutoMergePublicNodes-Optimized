# AutoNodes 每日报告

生成时间：2026-12-31 20:06:16

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/86 |
| 清理建议：禁用/降权 | 0/5 |
| 清理建议：优先/观察 | 0/81 |
| 原始节点数 | 78402 |
| 去重后节点数 | 27969 |
| TCP 可达数 | 3000 |
| 真测通过数 | 277 |
| verified 输出数 | 59 |
| global 输出数 | 277 |
| all 输出数 | 27969 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 34.0 |
| fetch | 5.4 |
| generate | 9.1 |
| geo | 26.1 |
| probe | 70.7 |
| real_test | 154.1 |
| tcp | 58.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 109 | 2 | 107 | 1.8% |
| hysteria2 | 3 | 3 | 0 | 100.0% |
| shadowsocks | 1730 | 234 | 1496 | 13.5% |
| socks | 3 | 0 | 3 | 0.0% |
| trojan | 2 | 0 | 2 | 0.0% |
| vless | 463 | 38 | 425 | 8.2% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 1957 |
| test_one_timeout:15.0s | 63 |
| 204:ClientOSError | 5 |
| 204:ProxyError | 4 |
| 204:TimeoutError | 3 |
| geo:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3392 |
| TimeoutError | 3228 |
| ConnectionRefusedError | 830 |
| OSError | 382 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4935 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 8969 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4509 |
| barry-far-vless | 0.255 | observe | 0 | None | 4695 |
| mahdibland-V2RayAggregator | 0.255 | observe | 0 | None | 4438 |
| ninja-vless | 0.245 | observe | 0 | None | 1757 |
| mheidari-all | 0.24 | downweight | 1294 | 0.16 | 19539 |
| 10ium-HighSpeed | 0.209 | observe | 0 | None | 839 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| zhangkai | 0.02 | downweight | 103 | 0.0 | 0 | 264 |
| tg-V2SayFree | 0.129 | observe | 1 | 0.0 | 0 | 26 |
| Surfboard-tg-mixed | 0.146 | downweight | 331 | 0.063 | 0 | 7341 |
| Au1rxx-base64 | 0.163 | downweight | 572 | 0.082 | 0 | 1995 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 8 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| downweight | zhangkai | 0.02 | 103 | 0.0 | 0 | 已测数量 >= 5 且评分偏低 |
| downweight | Surfboard-tg-mixed | 0.146 | 331 | 0.063 | 0 | 已测数量 >= 5 且评分偏低 |
| downweight | Au1rxx-base64 | 0.163 | 572 | 0.082 | 0 | 已测数量 >= 5 且评分偏低 |
| downweight | ermaozi-get_subscribe | 0.204 | 8 | 0.25 | 0 | 已测数量 >= 5 且评分偏低 |
| downweight | mheidari-all | 0.24 | 1294 | 0.16 | 0 | 已测数量 >= 5 且评分偏低 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 1 | 1 |
| tg-V2SayFree | 0.0 | 0 | 1 | 1 |
| zhangkai | 0.0 | 0 | 103 | 103 |
| Surfboard-tg-mixed | 0.063 | 21 | 310 | 331 |
| Au1rxx-base64 | 0.082 | 47 | 525 | 572 |
| mheidari-all | 0.16 | 207 | 1087 | 1294 |
| ermaozi-get_subscribe | 0.25 | 2 | 6 | 8 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 19539 | yes | 4.32 | 0 |
| SoliSpirit-all | 8969 | yes | 3.7 | 0 |
| Surfboard-tg-mixed | 7341 | yes | 3.85 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.47 | 0 |
| 10ium-ScrapeCategorize-Vless | 4935 | yes | 2.66 | 0 |
| barry-far-vless | 4695 | yes | 2.78 | 0 |
| Surfboard-tg-vless | 4509 | yes | 2.96 | 0 |
| mahdibland-V2RayAggregator | 4438 | yes | 2.44 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 2.83 | 0 |
| Au1rxx-base64 | 1995 | yes | 1.1 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| real_ok_drop_50pct | real-test ok dropped from 2319 to 277 |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| vless | 0.082 |
| http | 0.018 |
| trojan | 0.0 |
| socks | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 1957 |
| test_one_timeout | 63 |
| 204 | 12 |
| geo | 1 |
