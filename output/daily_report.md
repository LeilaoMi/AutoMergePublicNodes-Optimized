# AutoNodes 每日报告

生成时间：2026-12-19 12:37:58

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 4/82 |
| 原始节点数 | 80641 |
| 去重后节点数 | 29308 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1525 |
| verified 输出数 | 75 |
| global 输出数 | 300 |
| all 输出数 | 29308 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 27.0 |
| fetch | 9.1 |
| generate | 15.5 |
| geo | 1.5 |
| probe | 101.5 |
| real_test | 146.4 |
| tcp | 57.8 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 15 | 13 | 2 | 86.7% |
| shadowsocks | 1173 | 1111 | 62 | 94.7% |
| trojan | 18 | 16 | 2 | 88.9% |
| vless | 397 | 385 | 12 | 97.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 55 |
| speed:TimeoutError | 9 |
| 204:ClientOSError | 6 |
| 204:TimeoutError | 4 |
| speed:ClientOSError | 3 |
| speed:ClientPayloadError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4316 |
| TimeoutError | 3381 |
| ConnectionRefusedError | 864 |
| OSError | 236 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 611 | 0.939 | 16071 |
| Au1rxx-base64 | 1.0 | prefer | 503 | 0.982 | 1987 |
| Surfboard-tg-mixed | 1.0 | prefer | 467 | 0.931 | 8043 |
| ermaozi | 0.806 | prefer | 15 | 1.0 | 452 |
| tg-LonUp_M | 0.406 | observe | 4 | 1.0 | 149 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 13133 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4778 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3990 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.0 | disable-candidate | 0 | None | 5 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 6 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Hope_Net | 0.0 | 0 | None | 5 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.931 | 435 | 32 | 467 |
| mheidari-all | 0.939 | 574 | 37 | 611 |
| Au1rxx-base64 | 0.982 | 494 | 9 | 503 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 4 | 0 | 4 |
| ermaozi | 1.0 | 15 | 0 | 15 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16071 | yes | 7.01 | 0 |
| SoliSpirit-all | 13133 | yes | 5.67 | 0 |
| Surfboard-tg-mixed | 8043 | yes | 5.29 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 6.13 | 0 |
| barry-far-vless | 5075 | yes | 4.6 | 0 |
| Surfboard-tg-vless | 4905 | yes | 5.04 | 0 |
| 10ium-ScrapeCategorize-Vless | 4778 | yes | 4.39 | 0 |
| mahdibland-V2RayAggregator | 4601 | yes | 4.1 | 0 |
| MatinGhanbari-all-sub | 3990 | yes | 4.79 | 0 |
| Au1rxx-base64 | 1987 | yes | 0.42 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 55 |
| speed | 13 |
| 204 | 10 |
