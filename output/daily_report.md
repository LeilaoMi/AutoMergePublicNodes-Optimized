# AutoNodes 每日报告

生成时间：2026-12-21 15:53:20

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 88/89 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 4/84 |
| 原始节点数 | 85342 |
| 去重后节点数 | 30026 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1536 |
| verified 输出数 | 80 |
| global 输出数 | 300 |
| all 输出数 | 30026 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 0.4 |
| fetch | 8.4 |
| generate | 9.1 |
| geo | 1.3 |
| probe | 67.9 |
| real_test | 147.5 |
| tcp | 56.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 3 | 1 | 75.0% |
| http | 1 | 1 | 0 | 100.0% |
| hysteria2 | 15 | 14 | 1 | 93.3% |
| shadowsocks | 1300 | 1245 | 55 | 95.8% |
| trojan | 1 | 1 | 0 | 100.0% |
| vless | 290 | 272 | 18 | 93.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 63 |
| speed:TimeoutError | 4 |
| 204:TimeoutError | 4 |
| 204:ClientOSError | 2 |
| 204:ProxyError | 2 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4013 |
| TimeoutError | 3307 |
| ConnectionRefusedError | 922 |
| OSError | 361 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 647 | 0.94 | 17165 |
| Au1rxx-base64 | 1.0 | prefer | 484 | 0.975 | 1994 |
| Surfboard-tg-mixed | 1.0 | prefer | 447 | 0.949 | 8302 |
| ermaozi | 0.843 | prefer | 16 | 1.0 | 531 |
| peasoft-NoMoreWalls | 0.56 | observe | 8 | 1.0 | 265 |
| tg-V2SayFree | 0.401 | observe | 4 | 1.0 | 26 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| ermaozi-get_subscribe | 0.287 | observe | 3 | 0.667 | 472 |
| tg-LonUp_M | 0.26 | observe | 1 | 1.0 | 134 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4916 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-golestan_vpn | 0.0 | disable-candidate | 0 | None | 3 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 9 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-golestan_vpn | 0.0 | 0 | None | 3 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ermaozi-get_subscribe | 0.667 | 2 | 1 | 3 |
| mheidari-all | 0.94 | 608 | 39 | 647 |
| Surfboard-tg-mixed | 0.949 | 424 | 23 | 447 |
| Au1rxx-base64 | 0.975 | 472 | 12 | 484 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |
| tg-V2SayFree | 1.0 | 4 | 0 | 4 |
| peasoft-NoMoreWalls | 1.0 | 8 | 0 | 8 |
| ermaozi | 1.0 | 16 | 0 | 16 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 17165 | yes | 4.52 | 0 |
| SoliSpirit-all | 14257 | yes | 3.94 | 0 |
| Surfboard-tg-mixed | 8302 | yes | 4.11 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.37 | 0 |
| barry-far-vless | 5102 | yes | 2.78 | 0 |
| 10ium-ScrapeCategorize-Vless | 4916 | yes | 3.03 | 0 |
| Surfboard-tg-vless | 4814 | yes | 3.66 | 0 |
| mahdibland-V2RayAggregator | 4624 | yes | 1.99 | 0 |
| MatinGhanbari-all-sub | 3990 | yes | 2.83 | 0 |
| Au1rxx-base64 | 1994 | yes | 0.51 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 63 |
| 204 | 8 |
| speed | 4 |
