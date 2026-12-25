# AutoNodes 每日报告

生成时间：2026-12-25 18:57:52

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 81685 |
| 去重后节点数 | 29559 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1917 |
| verified 输出数 | 4 |
| global 输出数 | 300 |
| all 输出数 | 29559 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 34.2 |
| fetch | 6.2 |
| generate | 12.3 |
| geo | 1.5 |
| probe | 85.3 |
| real_test | 174.8 |
| tcp | 56.7 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| http | 1 | 1 | 0 | 100.0% |
| hysteria2 | 9 | 6 | 3 | 66.7% |
| shadowsocks | 1284 | 1238 | 46 | 96.4% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 2 | 1 | 1 | 50.0% |
| vless | 720 | 669 | 51 | 92.9% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 64 |
| 204:TimeoutError | 13 |
| speed:TimeoutError | 12 |
| 204:ClientOSError | 5 |
| 204:ProxyError | 4 |
| geo:ClientOSError | 2 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3957 |
| TimeoutError | 3097 |
| ConnectionRefusedError | 785 |
| OSError | 244 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 1324 | 0.943 | 17500 |
| Au1rxx-base64 | 1.0 | prefer | 573 | 0.965 | 1990 |
| Surfboard-tg-mixed | 1.0 | prefer | 106 | 0.953 | 7536 |
| ermaozi | 0.465 | observe | 5 | 1.0 | 644 |
| tg-LonUp_M | 0.445 | observe | 5 | 1.0 | 142 |
| SoliSpirit-all | 0.349 | observe | 3 | 0.667 | 13468 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ermaozi-get_subscribe | 0.279 | observe | 1 | 1.0 | 597 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4898 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1990 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 6 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 6 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 14 | 0 |
| tg-proxy_kafee | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 11 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 14 | 连续死亡次数 >= 2 |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 6 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 6 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| SoliSpirit-all | 0.667 | 2 | 1 | 3 |
| mheidari-all | 0.943 | 1249 | 75 | 1324 |
| Surfboard-tg-mixed | 0.953 | 101 | 5 | 106 |
| Au1rxx-base64 | 0.965 | 553 | 20 | 573 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 5 | 0 | 5 |
| tg-LonUp_M | 1.0 | 5 | 0 | 5 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17500 | yes | 5.29 | 0 |
| SoliSpirit-all | 13468 | yes | 4.25 | 0 |
| Surfboard-tg-mixed | 7536 | yes | 3.57 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.4 | 0 |
| 10ium-ScrapeCategorize-Vless | 4898 | yes | 3.79 | 0 |
| mahdibland-V2RayAggregator | 4698 | yes | 0.15 | 0 |
| barry-far-vless | 4529 | yes | 3.38 | 0 |
| Surfboard-tg-vless | 4333 | yes | 3.92 | 0 |
| MatinGhanbari-all-sub | 3995 | yes | 3.63 | 0 |
| Au1rxx-base64 | 1990 | yes | 0.08 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 64 |
| 204 | 22 |
| speed | 12 |
| geo | 3 |
