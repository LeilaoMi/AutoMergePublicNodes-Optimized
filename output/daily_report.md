# AutoNodes 每日报告

生成时间：2026-12-24 02:31:35

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/85 |
| 原始节点数 | 80897 |
| 去重后节点数 | 28781 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1257 |
| verified 输出数 | 5 |
| global 输出数 | 300 |
| all 输出数 | 28781 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 34.2 |
| fetch | 4.6 |
| generate | 10.4 |
| geo | 1.4 |
| probe | 77.1 |
| real_test | 131.6 |
| tcp | 56.3 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 2 | 1 | 66.7% |
| hysteria2 | 12 | 9 | 3 | 75.0% |
| shadowsocks | 520 | 504 | 16 | 96.9% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 5 | 5 | 0 | 100.0% |
| vless | 851 | 736 | 115 | 86.5% |
| vmess | 1 | 0 | 1 | 0.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 80 |
| speed:ClientOSError | 30 |
| speed:TimeoutError | 12 |
| 204:TimeoutError | 8 |
| geo:ClientOSError | 2 |
| geo:status | 2 |
| 204:ProxyError | 1 |
| 204:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4502 |
| TimeoutError | 2967 |
| ConnectionRefusedError | 780 |
| OSError | 243 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 350 | 0.969 | 1993 |
| Surfboard-tg-mixed | 1.0 | prefer | 64 | 0.969 | 7528 |
| mheidari-all | 0.954 | prefer | 972 | 0.874 | 16988 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 14000 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| ermaozi-get_subscribe | 0.324 | observe | 2 | 1.0 | 321 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4834 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1993 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 9 | 0 |
| moneyfly1-collectSub | 0.025 | observe | 0 | None | 1 | 0 |
| tg-ISVvpn | 0.025 | observe | 0 | None | 1 | 0 |
| tg-LonUp_M | 0.133 | observe | 1 | 0.0 | 0 | 136 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 11 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 9 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.874 | 850 | 122 | 972 |
| Surfboard-tg-mixed | 0.969 | 62 | 2 | 64 |
| Au1rxx-base64 | 0.969 | 339 | 11 | 350 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 2 | 0 | 2 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16988 | yes | 3.89 | 0 |
| SoliSpirit-all | 14000 | yes | 2.85 | 0 |
| Surfboard-tg-mixed | 7528 | yes | 2.98 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.21 | 0 |
| 10ium-ScrapeCategorize-Vless | 4834 | yes | 2.39 | 0 |
| mahdibland-V2RayAggregator | 4659 | yes | 1.26 | 0 |
| barry-far-vless | 4535 | yes | 2.27 | 0 |
| Surfboard-tg-vless | 4336 | yes | 2.49 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 2.53 | 0 |
| Au1rxx-base64 | 1993 | yes | 1.67 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| vmess | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 80 |
| speed | 42 |
| 204 | 10 |
| geo | 4 |
