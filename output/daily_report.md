# AutoNodes 每日报告

生成时间：2026-12-15 14:15:41

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 4/83 |
| 原始节点数 | 80128 |
| 去重后节点数 | 28653 |
| TCP 可达数 | 3000 |
| 真测通过数 | 440 |
| verified 输出数 | 39 |
| global 输出数 | 300 |
| all 输出数 | 28653 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 27.1 |
| fetch | 9.6 |
| generate | 15.6 |
| geo | 1.5 |
| probe | 98.5 |
| real_test | 88.7 |
| tcp | 85.3 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 1 | 1 | 50.0% |
| http | 19 | 19 | 0 | 100.0% |
| hysteria2 | 15 | 14 | 1 | 93.3% |
| shadowsocks | 279 | 223 | 56 | 79.9% |
| socks | 3 | 2 | 1 | 66.7% |
| trojan | 19 | 17 | 2 | 89.5% |
| vless | 211 | 166 | 45 | 78.7% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 70 |
| 204:ProxyError | 9 |
| 204:TimeoutError | 7 |
| 204:ClientOSError | 6 |
| speed:TimeoutError | 4 |
| cn-block:TimeoutError | 4 |
| cn-block:ClientOSError | 4 |
| speed:ClientOSError | 1 |
| speed:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 7003 |
| ConnectionRefusedError | 1083 |
| gaierror | 254 |
| OSError | 240 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.964 | prefer | 259 | 0.9 | 1696 |
| ermaozi | 0.936 | prefer | 19 | 1.0 | 376 |
| mheidari-all | 0.846 | prefer | 45 | 0.778 | 15385 |
| Surfboard-tg-mixed | 0.769 | prefer | 223 | 0.691 | 8032 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6752 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4946 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 13085 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5225 |
| barry-far-vless | 0.255 | observe | 0 | None | 5534 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.141 | observe | 1 | 0.0 | 0 | 343 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 10 |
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
| disable | tg-Letiranbreath | 0.0 | 0 | None | 503 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 498 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 381 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 359 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 358 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 350 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 328 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 323 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 247 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 234 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| Surfboard-tg-mixed | 0.691 | 154 | 69 | 223 |
| mheidari-all | 0.778 | 35 | 10 | 45 |
| Au1rxx-base64 | 0.9 | 233 | 26 | 259 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 19 | 0 | 19 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15385 | yes | 5.0 | 0 |
| SoliSpirit-all | 13085 | yes | 5.26 | 0 |
| Surfboard-tg-mixed | 8032 | yes | 3.97 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 4.42 | 0 |
| barry-far-vless | 5534 | yes | 3.67 | 0 |
| Surfboard-tg-vless | 5225 | yes | 4.42 | 0 |
| 10ium-ScrapeCategorize-Vless | 4946 | yes | 2.96 | 0 |
| mahdibland-V2RayAggregator | 4500 | yes | 1.35 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 4.77 | 0 |
| ninja-vless | 1791 | yes | 3.7 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 70 |
| 204 | 22 |
| cn-block | 8 |
| speed | 6 |
