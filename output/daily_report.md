# AutoNodes 每日报告

生成时间：2026-12-21 06:01:30

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 88/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/85 |
| 原始节点数 | 84372 |
| 去重后节点数 | 29550 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1501 |
| verified 输出数 | 80 |
| global 输出数 | 300 |
| all 输出数 | 29550 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 33.1 |
| fetch | 8.7 |
| generate | 15.6 |
| geo | 1.7 |
| probe | 103.7 |
| real_test | 148.6 |
| tcp | 57.6 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 0 | 1 | 0.0% |
| hysteria2 | 12 | 12 | 0 | 100.0% |
| shadowsocks | 1281 | 1222 | 59 | 95.4% |
| trojan | 2 | 2 | 0 | 100.0% |
| vless | 293 | 265 | 28 | 90.4% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 60 |
| speed:TimeoutError | 10 |
| speed:ClientOSError | 6 |
| 204:ClientOSError | 4 |
| 204:TimeoutError | 3 |
| geo:ClientOSError | 2 |
| 204:ProxyError | 2 |
| speed:ClientPayloadError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3981 |
| TimeoutError | 3439 |
| ConnectionRefusedError | 923 |
| OSError | 239 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 635 | 0.937 | 16444 |
| Surfboard-tg-mixed | 1.0 | prefer | 475 | 0.939 | 8359 |
| Au1rxx-base64 | 1.0 | prefer | 474 | 0.966 | 1991 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6732 |
| roosterkid-openproxylist-v2ray | 0.261 | observe | 1 | 1.0 | 150 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4849 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1991 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 13977 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4896 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 2 | 0 |
| ermaozi-get_subscribe | 0.145 | observe | 1 | 0.0 | 0 | 433 |
| ermaozi | 0.148 | observe | 1 | 0.0 | 0 | 505 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 5 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 2 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi | 0.0 | 0 | 1 | 1 |
| ermaozi-get_subscribe | 0.0 | 0 | 1 | 1 |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| mheidari-all | 0.937 | 595 | 40 | 635 |
| Surfboard-tg-mixed | 0.939 | 446 | 29 | 475 |
| Au1rxx-base64 | 0.966 | 458 | 16 | 474 |
| roosterkid-openproxylist-v2ray | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16444 | yes | 7.44 | 0 |
| SoliSpirit-all | 13977 | yes | 6.01 | 0 |
| Surfboard-tg-mixed | 8359 | yes | 5.56 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.91 | 0 |
| barry-far-vless | 5100 | yes | 5.03 | 0 |
| Surfboard-tg-vless | 4896 | yes | 5.28 | 0 |
| 10ium-ScrapeCategorize-Vless | 4849 | yes | 4.71 | 0 |
| mahdibland-V2RayAggregator | 4624 | yes | 3.99 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 4.81 | 0 |
| Au1rxx-base64 | 1991 | yes | 3.42 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| anytls | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 60 |
| speed | 17 |
| 204 | 9 |
| geo | 2 |
