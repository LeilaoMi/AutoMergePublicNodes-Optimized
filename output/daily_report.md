# AutoNodes 每日报告

生成时间：2026-12-23 14:07:09

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 88/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 4/84 |
| 原始节点数 | 82763 |
| 去重后节点数 | 29786 |
| TCP 可达数 | 3000 |
| 真测通过数 | 981 |
| verified 输出数 | 8 |
| global 输出数 | 300 |
| all 输出数 | 29786 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 33.6 |
| fetch | 7.0 |
| generate | 9.9 |
| geo | 1.5 |
| probe | 66.5 |
| real_test | 108.3 |
| tcp | 59.7 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 4 | 0 | 100.0% |
| hysteria2 | 6 | 5 | 1 | 83.3% |
| shadowsocks | 234 | 206 | 28 | 88.0% |
| socks | 6 | 6 | 0 | 100.0% |
| vless | 819 | 760 | 59 | 92.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 43 |
| speed:TimeoutError | 28 |
| 204:ProxyError | 7 |
| 204:TimeoutError | 5 |
| 204:ClientOSError | 2 |
| geo:ProxyError | 1 |
| speed:ProxyError | 1 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4455 |
| TimeoutError | 3388 |
| ConnectionRefusedError | 860 |
| OSError | 243 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 270 | 0.948 | 1994 |
| mheidari-all | 0.994 | prefer | 507 | 0.915 | 16888 |
| Surfboard-tg-mixed | 0.97 | prefer | 261 | 0.893 | 7556 |
| ermaozi | 0.707 | prefer | 12 | 1.0 | 499 |
| Surfboard-tg-vless | 0.661 | observe | 12 | 0.833 | 4398 |
| ermaozi-get_subscribe | 0.418 | observe | 4 | 1.0 | 450 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 14349 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4834 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1994 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 8 | 0 |
| tg-V2SayFree | 0.129 | observe | 1 | 0.0 | 0 | 26 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 6 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 8 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-V2SayFree | 0.0 | 0 | 1 | 1 |
| Surfboard-tg-vless | 0.833 | 10 | 2 | 12 |
| Surfboard-tg-mixed | 0.893 | 233 | 28 | 261 |
| mheidari-all | 0.915 | 464 | 43 | 507 |
| Au1rxx-base64 | 0.948 | 256 | 14 | 270 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 4 | 0 | 4 |
| ermaozi | 1.0 | 12 | 0 | 12 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16888 | yes | 3.53 | 0 |
| SoliSpirit-all | 14349 | yes | 3.83 | 0 |
| Surfboard-tg-mixed | 7556 | yes | 2.58 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.9 | 0 |
| 10ium-ScrapeCategorize-Vless | 4834 | yes | 2.23 | 0 |
| mahdibland-V2RayAggregator | 4632 | yes | 2.1 | 0 |
| barry-far-vless | 4519 | yes | 2.4 | 0 |
| Surfboard-tg-vless | 4398 | yes | 2.67 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 2.71 | 0 |
| Au1rxx-base64 | 1994 | yes | 1.78 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 43 |
| speed | 29 |
| 204 | 14 |
| geo | 2 |
