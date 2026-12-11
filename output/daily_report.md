# AutoNodes 每日报告

生成时间：2026-12-11 15:28:59

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/107 |
| 清理建议：禁用/降权 | 20/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 76536 |
| 去重后节点数 | 28660 |
| TCP 可达数 | 3000 |
| 真测通过数 | 242 |
| verified 输出数 | 49 |
| global 输出数 | 245 |
| all 输出数 | 28660 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 25.1 |
| fetch | 5.6 |
| generate | 15.3 |
| geo | 1.6 |
| probe | 97.0 |
| real_test | 68.9 |
| tcp | 85.2 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 5 | 4 | 1 | 80.0% |
| http | 19 | 19 | 0 | 100.0% |
| hysteria2 | 17 | 16 | 1 | 94.1% |
| shadowsocks | 115 | 101 | 14 | 87.8% |
| socks | 4 | 4 | 0 | 100.0% |
| trojan | 1 | 1 | 0 | 100.0% |
| vless | 173 | 101 | 72 | 58.4% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 54 |
| cn-block:ClientOSError | 7 |
| 204:ClientOSError | 7 |
| 204:TimeoutError | 7 |
| 204:ProxyError | 5 |
| cn-block:ProxyError | 2 |
| speed:TimeoutError | 2 |
| speed:ClientOSError | 2 |
| cn-block:TimeoutError | 1 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| TimeoutError | 7055 |
| ConnectionRefusedError | 1088 |
| gaierror | 252 |
| OSError | 239 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.998 | prefer | 47 | 0.936 | 8288 |
| zhangkai | 0.856 | prefer | 17 | 1.0 | 27 |
| mheidari-all | 0.755 | prefer | 201 | 0.677 | 15121 |
| Au1rxx-base64 | 0.686 | observe | 60 | 0.683 | 224 |
| ermaozi-get_subscribe | 0.371 | observe | 3 | 1.0 | 326 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 12759 |
| ermaozi | 0.313 | observe | 2 | 1.0 | 54 |
| tg-LonUp_M | 0.275 | observe | 3 | 0.667 | 163 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4901 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 9 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-PrivateVPNs | 0.175 | observe | 0 | None | 0 | 12 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Letiranbreath | 0.0 | 0 | None | 497 | 连续死亡次数 >= 2 |
| disable | snakem982 | 0.0 | 0 | None | 492 | 连续死亡次数 >= 2 |
| disable | tg-ernoxin_shop | 0.0 | 0 | None | 375 | 连续死亡次数 >= 2 |
| disable | abc-configs-readme-latest30 | 0.0 | 0 | None | 353 | 连续死亡次数 >= 2 |
| disable | tg-abc_configs | 0.0 | 0 | None | 352 | 连续死亡次数 >= 2 |
| disable | tg-Parsashonam | 0.0 | 0 | None | 344 | 连续死亡次数 >= 2 |
| disable | nscl5-all | 0.0 | 0 | None | 322 | 连续死亡次数 >= 2 |
| disable | mfuu-v2ray | 0.0 | 0 | None | 317 | 连续死亡次数 >= 2 |
| disable | tg-CaV2ray | 0.0 | 0 | None | 241 | 连续死亡次数 >= 2 |
| disable | tg-AzadNet | 0.0 | 0 | None | 228 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.667 | 2 | 1 | 3 |
| mheidari-all | 0.677 | 136 | 65 | 201 |
| Au1rxx-base64 | 0.683 | 41 | 19 | 60 |
| Surfboard-tg-mixed | 0.936 | 44 | 3 | 47 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 2 | 0 | 2 |
| ermaozi-get_subscribe | 1.0 | 3 | 0 | 3 |
| zhangkai | 1.0 | 17 | 0 | 17 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15121 | yes | 5.02 | 0 |
| SoliSpirit-all | 12759 | yes | 2.73 | 0 |
| Surfboard-tg-mixed | 8288 | yes | 3.76 | 0 |
| xiaoji235-airport-v2ray-all | 6752 | yes | 2.43 | 0 |
| barry-far-vless | 5580 | yes | 1.0 | 0 |
| Surfboard-tg-vless | 5358 | yes | 2.67 | 0 |
| 10ium-ScrapeCategorize-Vless | 4901 | yes | 2.09 | 0 |
| mahdibland-V2RayAggregator | 4486 | yes | 2.18 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 1.65 | 0 |
| ninja-vless | 1791 | yes | 2.33 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| real_ok_drop_50pct | real-test ok dropped from 491 to 242 |

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 54 |
| 204 | 19 |
| cn-block | 10 |
| speed | 4 |
| geo | 1 |
