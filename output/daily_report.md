# AutoNodes 每日报告

生成时间：2026-12-22 14:28:37

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 87/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/85 |
| 原始节点数 | 84574 |
| 去重后节点数 | 30210 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1733 |
| verified 输出数 | 80 |
| global 输出数 | 300 |
| all 输出数 | 30210 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 33.3 |
| fetch | 10.7 |
| generate | 13.2 |
| geo | 1.6 |
| probe | 92.3 |
| real_test | 164.7 |
| tcp | 63.6 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 2 | 1 | 66.7% |
| http | 1 | 1 | 0 | 100.0% |
| hysteria2 | 2 | 2 | 0 | 100.0% |
| shadowsocks | 1341 | 1258 | 83 | 93.8% |
| socks | 7 | 6 | 1 | 85.7% |
| trojan | 1 | 1 | 0 | 100.0% |
| vless | 483 | 463 | 20 | 95.9% |
| vmess | 1 | 0 | 1 | 0.0% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 72 |
| speed:TimeoutError | 25 |
| 204:TimeoutError | 3 |
| 204:ProxyError | 2 |
| 204:ClientOSError | 2 |
| geo:ProxyError | 1 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 6409 |
| TimeoutError | 2952 |
| ConnectionRefusedError | 692 |
| OSError | 117 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 534 | 0.978 | 1994 |
| Surfboard-tg-mixed | 1.0 | prefer | 520 | 0.952 | 8083 |
| mheidari-all | 0.993 | prefer | 760 | 0.914 | 17862 |
| ermaozi | 0.619 | observe | 11 | 0.909 | 508 |
| SoliSpirit-all | 0.489 | observe | 6 | 0.833 | 14426 |
| tg-LonUp_M | 0.317 | observe | 2 | 1.0 | 149 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6732 |
| ermaozi-get_subscribe | 0.286 | observe | 3 | 0.667 | 445 |
| tg-oneclickvpnkeys | 0.258 | observe | 1 | 1.0 | 64 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4860 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 5 | 0 |
| chromego_merge | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 5 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| ermaozi-get_subscribe | 0.667 | 2 | 1 | 3 |
| SoliSpirit-all | 0.833 | 5 | 1 | 6 |
| ermaozi | 0.909 | 10 | 1 | 11 |
| mheidari-all | 0.914 | 695 | 65 | 760 |
| Surfboard-tg-mixed | 0.952 | 495 | 25 | 520 |
| Au1rxx-base64 | 0.978 | 522 | 12 | 534 |
| tg-oneclickvpnkeys | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17862 | yes | 5.42 | 0 |
| SoliSpirit-all | 14426 | yes | 5.79 | 0 |
| Surfboard-tg-mixed | 8083 | yes | 4.86 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.78 | 0 |
| 10ium-ScrapeCategorize-Vless | 4860 | yes | 4.36 | 0 |
| barry-far-vless | 4806 | yes | 3.39 | 0 |
| mahdibland-V2RayAggregator | 4683 | yes | 2.38 | 0 |
| Surfboard-tg-vless | 4609 | yes | 4.58 | 0 |
| MatinGhanbari-all-sub | 3996 | yes | 4.65 | 0 |
| Au1rxx-base64 | 1994 | yes | 3.15 | 0 |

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
| test_one_timeout | 72 |
| speed | 25 |
| 204 | 7 |
| geo | 2 |
