# AutoNodes 每日报告

生成时间：2026-12-26 06:19:12

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 83248 |
| 去重后节点数 | 30074 |
| TCP 可达数 | 3000 |
| 真测通过数 | 2194 |
| verified 输出数 | 4 |
| global 输出数 | 300 |
| all 输出数 | 30074 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 25.4 |
| fetch | 4.6 |
| generate | 9.8 |
| geo | 1.4 |
| probe | 69.7 |
| real_test | 158.2 |
| tcp | 55.2 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 1 | 1 | 0 | 100.0% |
| hysteria2 | 11 | 10 | 1 | 90.9% |
| shadowsocks | 1574 | 1513 | 61 | 96.1% |
| socks | 2 | 2 | 0 | 100.0% |
| trojan | 1 | 1 | 0 | 100.0% |
| vless | 695 | 667 | 28 | 96.0% |
| vmess | 1 | 0 | 1 | 0.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 60 |
| speed:TimeoutError | 11 |
| 204:ProxyError | 6 |
| 204:TimeoutError | 4 |
| geo:TimeoutError | 3 |
| 204:ClientOSError | 3 |
| geo:ProxyError | 2 |
| latency-too-low:20.2ms | 1 |
| latency-too-low:24.0ms | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3544 |
| TimeoutError | 3176 |
| ConnectionRefusedError | 832 |
| OSError | 250 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 1340 | 0.965 | 18844 |
| Au1rxx-base64 | 1.0 | prefer | 504 | 0.966 | 1991 |
| Surfboard-tg-mixed | 1.0 | prefer | 437 | 0.938 | 7557 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ermaozi | 0.334 | observe | 2 | 1.0 | 575 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4898 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1991 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 13605 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 7 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 7 | 0 |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 15 | 0 |
| chromego_merge | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 15 | 连续死亡次数 >= 2 |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 7 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 7 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.938 | 410 | 27 | 437 |
| mheidari-all | 0.965 | 1293 | 47 | 1340 |
| Au1rxx-base64 | 0.966 | 487 | 17 | 504 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 18844 | yes | 3.79 | 0 |
| SoliSpirit-all | 13605 | yes | 3.3 | 0 |
| Surfboard-tg-mixed | 7557 | yes | 2.9 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.63 | 0 |
| 10ium-ScrapeCategorize-Vless | 4898 | yes | 2.64 | 0 |
| mahdibland-V2RayAggregator | 4787 | yes | 1.27 | 0 |
| barry-far-vless | 4611 | yes | 2.78 | 0 |
| Surfboard-tg-vless | 4471 | yes | 3.0 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 2.04 | 0 |
| Au1rxx-base64 | 1991 | yes | 1.23 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| vmess | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 60 |
| 204 | 13 |
| speed | 11 |
| geo | 5 |
| latency-too-low | 2 |
