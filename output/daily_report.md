# AutoNodes 每日报告

生成时间：2026-12-05 08:07:02

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 4/83 |
| 原始节点数 | 78255 |
| 去重后节点数 | 28044 |
| TCP 可达数 | 3000 |
| 真测通过数 | 423 |
| verified 输出数 | 108 |
| global 输出数 | 300 |
| all 输出数 | 28044 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 22.1 |
| fetch | 5.4 |
| generate | 14.6 |
| geo | 1.7 |
| probe | 92.0 |
| real_test | 71.5 |
| tcp | 79.7 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 44 | 44 | 0 | 100.0% |
| hysteria2 | 19 | 17 | 2 | 89.5% |
| shadowsocks | 239 | 179 | 60 | 74.9% |
| socks | 3 | 3 | 0 | 100.0% |
| trojan | 6 | 6 | 0 | 100.0% |
| vless | 217 | 177 | 40 | 81.6% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 72 |
| 204:TimeoutError | 7 |
| 204:ProxyError | 6 |
| speed:ClientOSError | 6 |
| speed:TimeoutError | 5 |
| 204:ClientOSError | 3 |
| cn-block:ClientOSError | 2 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6856 |
| ConnectionRefusedError | 1025 |
| gaierror | 264 |
| OSError | 238 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| ermaozi | 0.997 | prefer | 47 | 1.0 | 428 |
| Au1rxx-base64 | 0.956 | prefer | 262 | 0.889 | 1731 |
| mheidari-all | 0.772 | prefer | 24 | 0.708 | 14776 |
| Surfboard-tg-mixed | 0.735 | prefer | 192 | 0.656 | 8216 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6752 |
| tg-proxy_mtm | 0.267 | observe | 1 | 1.0 | 302 |
| ripaojiedian-freenode | 0.256 | observe | 1 | 1.0 | 23 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4685 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 11912 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 11 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 4 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 487 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 482 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 365 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 343 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 342 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 334 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 312 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 307 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 231 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 218 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.656 | 126 | 66 | 192 |
| mheidari-all | 0.708 | 17 | 7 | 24 |
| Au1rxx-base64 | 0.889 | 233 | 29 | 262 |
| ripaojiedian-freenode | 1.0 | 1 | 0 | 1 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| tg-proxy_mtm | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 47 | 0 | 47 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14776 | yes | 5.03 | 0 |
| SoliSpirit-all | 11912 | yes | 3.45 | 0 |
| Surfboard-tg-mixed | 8216 | yes | 3.48 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 2.68 | 0 |
| barry-far-vless | 5528 | yes | 1.18 | 0 |
| Surfboard-tg-vless | 5315 | yes | 2.12 | 0 |
| 10ium-ScrapeCategorize-Vless | 4685 | yes | 2.08 | 0 |
| mahdibland-V2RayAggregator | 4437 | yes | 1.56 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 2.35 | 0 |
| ninja-vless | 1791 | yes | 2.18 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 72 |
| 204 | 16 |
| speed | 11 |
| cn-block | 2 |
| geo | 1 |
