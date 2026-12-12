# AutoNodes 每日报告

生成时间：2026-12-12 09:50:48

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 4/83 |
| 原始节点数 | 79238 |
| 去重后节点数 | 28302 |
| TCP 可达数 | 3000 |
| 真测通过数 | 342 |
| verified 输出数 | 36 |
| global 输出数 | 300 |
| all 输出数 | 28302 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 24.2 |
| fetch | 6.9 |
| generate | 15.2 |
| geo | 1.5 |
| probe | 96.2 |
| real_test | 73.3 |
| tcp | 82.4 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 3 | 0 | 100.0% |
| http | 17 | 17 | 0 | 100.0% |
| hysteria2 | 19 | 15 | 4 | 78.9% |
| shadowsocks | 285 | 221 | 64 | 77.5% |
| socks | 1 | 0 | 1 | 0.0% |
| trojan | 8 | 6 | 2 | 75.0% |
| vless | 114 | 80 | 34 | 70.2% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 72 |
| speed:ClientOSError | 6 |
| cn-block:ClientOSError | 5 |
| 204:TimeoutError | 5 |
| speed:TimeoutError | 5 |
| 204:ProxyError | 4 |
| geo:ClientOSError | 2 |
| cn-block:ProxyError | 2 |
| 204:ClientOSError | 1 |
| speed:ClientPayloadError | 1 |
| geo:ProxyError | 1 |
| cn-block:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 6728 |
| ConnectionRefusedError | 1056 |
| gaierror | 328 |
| OSError | 240 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 0.95 | prefer | 44 | 0.886 | 14632 |
| Au1rxx-base64 | 0.898 | prefer | 196 | 0.832 | 1741 |
| zhangkai | 0.856 | prefer | 17 | 1.0 | 27 |
| Surfboard-tg-mixed | 0.732 | prefer | 185 | 0.654 | 8258 |
| ermaozi-get_subscribe | 0.324 | observe | 2 | 1.0 | 326 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4899 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12859 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5317 |
| barry-far-vless | 0.255 | observe | 0 | None | 5538 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.096 | observe | 3 | 0.0 | 0 | 170 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 7 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 498 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 493 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 376 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 354 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 353 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 345 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 323 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 318 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 242 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 229 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.0 | 0 | 3 | 3 |
| Surfboard-tg-mixed | 0.654 | 121 | 64 | 185 |
| Au1rxx-base64 | 0.832 | 163 | 33 | 196 |
| mheidari-all | 0.886 | 39 | 5 | 44 |
| ermaozi-get_subscribe | 1.0 | 2 | 0 | 2 |
| zhangkai | 1.0 | 17 | 0 | 17 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 14632 | yes | 5.54 | 0 |
| SoliSpirit-all | 12859 | yes | 1.68 | 0 |
| Surfboard-tg-mixed | 8258 | yes | 3.83 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 2.92 | 0 |
| barry-far-vless | 5538 | yes | 1.66 | 0 |
| Surfboard-tg-vless | 5317 | yes | 4.07 | 0 |
| 10ium-ScrapeCategorize-Vless | 4899 | yes | 1.3 | 0 |
| mahdibland-V2RayAggregator | 4470 | yes | 3.43 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 1.81 | 0 |
| ninja-vless | 1791 | yes | 3.58 | 0 |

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
| test_one_timeout | 72 |
| speed | 12 |
| 204 | 10 |
| cn-block | 8 |
| geo | 3 |
