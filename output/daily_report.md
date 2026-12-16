# AutoNodes 每日报告

生成时间：2026-12-16 08:47:36

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 4/83 |
| 原始节点数 | 79822 |
| 去重后节点数 | 28424 |
| TCP 可达数 | 3000 |
| 真测通过数 | 387 |
| verified 输出数 | 37 |
| global 输出数 | 300 |
| all 输出数 | 28424 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 33.5 |
| fetch | 5.9 |
| generate | 11.9 |
| geo | 1.4 |
| probe | 79.1 |
| real_test | 80.7 |
| tcp | 84.9 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 1 | 1 | 50.0% |
| http | 19 | 19 | 0 | 100.0% |
| hysteria2 | 15 | 13 | 2 | 86.7% |
| shadowsocks | 173 | 159 | 14 | 91.9% |
| socks | 2 | 1 | 1 | 50.0% |
| trojan | 19 | 18 | 1 | 94.7% |
| vless | 238 | 177 | 61 | 74.4% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 49 |
| 204:TimeoutError | 7 |
| geo:ClientOSError | 7 |
| cn-block:ClientOSError | 4 |
| 204:ProxyError | 4 |
| speed:TimeoutError | 3 |
| cn-block:TimeoutError | 2 |
| speed:ClientOSError | 1 |
| 204:ClientOSError | 1 |
| geo:TimeoutError | 1 |
| cn-block:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6937 |
| ConnectionRefusedError | 1074 |
| OSError | 235 |
| gaierror | 167 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.987 | prefer | 288 | 0.917 | 1826 |
| ermaozi | 0.94 | prefer | 19 | 1.0 | 452 |
| Surfboard-tg-mixed | 0.906 | prefer | 21 | 0.857 | 8141 |
| mheidari-all | 0.701 | prefer | 138 | 0.623 | 15407 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6752 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4899 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12403 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5153 |
| barry-far-vless | 0.255 | observe | 0 | None | 5361 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.025 | observe | 0 | None | 1 | 0 |
| ermaozi-get_subscribe | 0.143 | observe | 1 | 0.0 | 0 | 391 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 11 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 504 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 499 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 382 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 360 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 359 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 351 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 329 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 324 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 248 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 235 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.623 | 86 | 52 | 138 |
| Surfboard-tg-mixed | 0.857 | 18 | 3 | 21 |
| Au1rxx-base64 | 0.917 | 264 | 24 | 288 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 19 | 0 | 19 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15407 | yes | 4.68 | 0 |
| SoliSpirit-all | 12403 | yes | 1.71 | 0 |
| Surfboard-tg-mixed | 8141 | yes | 4.03 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 1.3 | 0 |
| barry-far-vless | 5361 | yes | 0.72 | 0 |
| Surfboard-tg-vless | 5153 | yes | 2.95 | 0 |
| 10ium-ScrapeCategorize-Vless | 4899 | yes | 0.53 | 0 |
| mahdibland-V2RayAggregator | 4500 | yes | 2.63 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 0.59 | 0 |
| Au1rxx-base64 | 1826 | yes | 2.67 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 49 |
| 204 | 12 |
| geo | 8 |
| cn-block | 7 |
| speed | 4 |
