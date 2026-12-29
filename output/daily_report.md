# AutoNodes 每日报告

生成时间：2026-12-29 07:29:47

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 3/1 |
| 清理建议：优先/观察 | 2/83 |
| 原始节点数 | 76844 |
| 去重后节点数 | 26634 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1110 |
| verified 输出数 | 2 |
| global 输出数 | 300 |
| all 输出数 | 26634 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 34.4 |
| fetch | 4.7 |
| generate | 9.1 |
| geo | 1.5 |
| probe | 67.9 |
| real_test | 117.1 |
| tcp | 58.9 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| http | 2 | 1 | 1 | 50.0% |
| hysteria2 | 9 | 8 | 1 | 88.9% |
| shadowsocks | 702 | 435 | 267 | 62.0% |
| socks | 4 | 0 | 4 | 0.0% |
| trojan | 3 | 2 | 1 | 66.7% |
| vless | 1037 | 663 | 374 | 63.9% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 601 |
| test_one_timeout:15.0s | 23 |
| 204:ProxyError | 10 |
| speed:TimeoutError | 7 |
| 204:TimeoutError | 3 |
| 204:ClientOSError | 2 |
| geo:TimeoutError | 1 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4152 |
| TimeoutError | 3016 |
| ConnectionRefusedError | 789 |
| OSError | 243 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.73 | prefer | 647 | 0.651 | 1995 |
| mheidari-all | 0.705 | prefer | 1050 | 0.626 | 16921 |
| Surfboard-tg-mixed | 0.651 | observe | 47 | 0.574 | 7843 |
| ripaojiedian-freenode | 0.312 | observe | 2 | 1.0 | 29 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4633 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 9107 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4746 |
| barry-far-vless | 0.255 | observe | 0 | None | 4937 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| chromego_merge | 0.0 | disable-candidate | 0 | None | 4 | 0 |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 15 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 15 | 0 |
| tg-LonUp_M | 0.166 | observe | 4 | 0.25 | 0 | 142 |
| ermaozi | 0.171 | downweight | 5 | 0.2 | 0 | 604 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 12 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 15 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 15 | 连续死亡次数 >= 2 |
| disable | chromego_merge | 0.0 | 0 | None | 4 | 连续死亡次数 >= 2 |
| downweight | ermaozi | 0.171 | 5 | 0.2 | 0 | 已测数量 >= 5 且评分偏低 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 1 | 1 |
| ermaozi | 0.2 | 1 | 4 | 5 |
| tg-LonUp_M | 0.25 | 1 | 3 | 4 |
| peasoft-NoMoreWalls | 0.5 | 1 | 1 | 2 |
| Surfboard-tg-mixed | 0.574 | 27 | 20 | 47 |
| mheidari-all | 0.626 | 657 | 393 | 1050 |
| Au1rxx-base64 | 0.651 | 421 | 226 | 647 |
| ripaojiedian-freenode | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16921 | yes | 3.82 | 0 |
| SoliSpirit-all | 9107 | yes | 3.29 | 0 |
| Surfboard-tg-mixed | 7843 | yes | 3.51 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.75 | 0 |
| barry-far-vless | 4937 | yes | 3.12 | 0 |
| Surfboard-tg-vless | 4746 | yes | 1.45 | 0 |
| 10ium-ScrapeCategorize-Vless | 4633 | yes | 3.02 | 0 |
| mahdibland-V2RayAggregator | 4218 | yes | 1.05 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 2.8 | 0 |
| Au1rxx-base64 | 1995 | yes | 1.48 | 0 |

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
| speed | 608 |
| test_one_timeout | 23 |
| 204 | 15 |
| geo | 2 |
