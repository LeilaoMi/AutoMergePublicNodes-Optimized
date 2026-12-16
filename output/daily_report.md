# AutoNodes 每日报告

生成时间：2026-12-16 16:38:55

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 4/83 |
| 原始节点数 | 78828 |
| 去重后节点数 | 28331 |
| TCP 可达数 | 3000 |
| 真测通过数 | 468 |
| verified 输出数 | 32 |
| global 输出数 | 300 |
| all 输出数 | 28331 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 24.9 |
| fetch | 7.7 |
| generate | 10.1 |
| geo | 1.4 |
| probe | 80.0 |
| real_test | 80.8 |
| tcp | 74.2 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| hysteria2 | 12 | 12 | 0 | 100.0% |
| shadowsocks | 329 | 268 | 61 | 81.5% |
| socks | 2 | 2 | 0 | 100.0% |
| trojan | 18 | 15 | 3 | 83.3% |
| vless | 208 | 170 | 38 | 81.7% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 76 |
| 204:TimeoutError | 8 |
| cn-block:TimeoutError | 5 |
| speed:TimeoutError | 4 |
| cn-block:ClientOSError | 3 |
| 204:ClientOSError | 2 |
| 204:ProxyError | 2 |
| speed:ProxyError | 1 |
| speed:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4974 |
| TimeoutError | 3375 |
| ConnectionRefusedError | 909 |
| OSError | 236 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.968 | prefer | 268 | 0.896 | 1883 |
| ermaozi | 0.893 | prefer | 19 | 0.947 | 445 |
| Surfboard-tg-mixed | 0.829 | prefer | 213 | 0.751 | 8091 |
| mheidari-all | 0.811 | prefer | 65 | 0.738 | 15335 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ermaozi-get_subscribe | 0.271 | observe | 1 | 1.0 | 399 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4848 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3993 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5122 |
| barry-far-vless | 0.255 | observe | 0 | None | 5330 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.025 | observe | 0 | None | 1 | 0 |
| tg-proxy_kafee | 0.025 | observe | 0 | None | 1 | 0 |
| SoliSpirit-all | 0.17 | observe | 3 | 0.0 | 0 | 12059 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 8 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 505 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 500 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 383 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 361 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 360 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 352 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 330 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 325 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 249 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 236 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| SoliSpirit-all | 0.0 | 0 | 3 | 3 |
| mheidari-all | 0.738 | 48 | 17 | 65 |
| Surfboard-tg-mixed | 0.751 | 160 | 53 | 213 |
| Au1rxx-base64 | 0.896 | 240 | 28 | 268 |
| ermaozi | 0.947 | 18 | 1 | 19 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15335 | yes | 3.85 | 0 |
| SoliSpirit-all | 12059 | yes | 1.46 | 0 |
| Surfboard-tg-mixed | 8091 | yes | 2.56 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.08 | 0 |
| barry-far-vless | 5330 | yes | 0.43 | 0 |
| Surfboard-tg-vless | 5122 | yes | 2.3 | 0 |
| 10ium-ScrapeCategorize-Vless | 4848 | yes | 1.26 | 0 |
| mahdibland-V2RayAggregator | 4500 | yes | 2.08 | 0 |
| MatinGhanbari-all-sub | 3993 | yes | 1.13 | 0 |
| Au1rxx-base64 | 1883 | yes | 2.05 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| verified_downtrend_4_runs | verified output decreased for 4 consecutive runs |

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 76 |
| 204 | 12 |
| cn-block | 8 |
| speed | 6 |
