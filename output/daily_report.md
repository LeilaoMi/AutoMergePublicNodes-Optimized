# AutoNodes 每日报告

生成时间：2026-12-22 00:55:07

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 4/84 |
| 原始节点数 | 85535 |
| 去重后节点数 | 30357 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1733 |
| verified 输出数 | 80 |
| global 输出数 | 300 |
| all 输出数 | 30357 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 25.4 |
| fetch | 8.7 |
| generate | 16.6 |
| geo | 1.6 |
| probe | 99.1 |
| real_test | 135.0 |
| tcp | 58.8 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 2 | 1 | 66.7% |
| http | 3 | 3 | 0 | 100.0% |
| hysteria2 | 13 | 12 | 1 | 92.3% |
| shadowsocks | 1342 | 1296 | 46 | 96.6% |
| socks | 7 | 5 | 2 | 71.4% |
| trojan | 1 | 0 | 1 | 0.0% |
| vless | 435 | 415 | 20 | 95.4% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 53 |
| speed:ClientOSError | 13 |
| speed:TimeoutError | 3 |
| 204:ProxyError | 1 |
| speed:ClientPayloadError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3794 |
| TimeoutError | 3540 |
| ConnectionRefusedError | 912 |
| OSError | 244 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 865 | 0.941 | 16701 |
| Au1rxx-base64 | 1.0 | prefer | 517 | 0.99 | 1995 |
| Surfboard-tg-mixed | 1.0 | prefer | 392 | 0.972 | 8302 |
| ermaozi | 0.85 | prefer | 19 | 0.895 | 510 |
| SoliSpirit-all | 0.438 | observe | 3 | 1.0 | 14584 |
| tg-oneclickvpnkeys | 0.361 | observe | 3 | 1.0 | 67 |
| ermaozi-get_subscribe | 0.287 | observe | 3 | 0.667 | 471 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4916 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 4 | 0 |
| tg-proxy_kafee | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 6 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 4 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| ermaozi-get_subscribe | 0.667 | 2 | 1 | 3 |
| ermaozi | 0.895 | 17 | 2 | 19 |
| mheidari-all | 0.941 | 814 | 51 | 865 |
| Surfboard-tg-mixed | 0.972 | 381 | 11 | 392 |
| Au1rxx-base64 | 0.99 | 512 | 5 | 517 |
| tg-oneclickvpnkeys | 1.0 | 3 | 0 | 3 |
| SoliSpirit-all | 1.0 | 3 | 0 | 3 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16701 | yes | 7.57 | 0 |
| SoliSpirit-all | 14584 | yes | 6.14 | 0 |
| Surfboard-tg-mixed | 8302 | yes | 5.42 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 4.29 | 0 |
| mahdibland-V2RayAggregator | 5175 | yes | 2.71 | 0 |
| barry-far-vless | 5025 | yes | 5.63 | 0 |
| 10ium-ScrapeCategorize-Vless | 4916 | yes | 4.78 | 0 |
| Surfboard-tg-vless | 4814 | yes | 5.15 | 0 |
| MatinGhanbari-all-sub | 3992 | yes | 4.88 | 0 |
| Au1rxx-base64 | 1995 | yes | 2.77 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| trojan | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 53 |
| speed | 17 |
| 204 | 1 |
