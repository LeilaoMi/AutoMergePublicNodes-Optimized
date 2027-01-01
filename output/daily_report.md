# AutoNodes 每日报告

生成时间：2027-01-01 20:10:53

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/86 |
| 清理建议：禁用/降权 | 1/1 |
| 清理建议：优先/观察 | 0/84 |
| 原始节点数 | 77461 |
| 去重后节点数 | 29372 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1184 |
| verified 输出数 | 52 |
| global 输出数 | 300 |
| all 输出数 | 29372 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 26.8 |
| fetch | 10.8 |
| generate | 15.8 |
| geo | 1.5 |
| probe | 99.4 |
| real_test | 180.3 |
| tcp | 62.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 3 | 0 | 100.0% |
| http | 55 | 4 | 51 | 7.3% |
| hysteria2 | 9 | 8 | 1 | 88.9% |
| shadowsocks | 1487 | 767 | 720 | 51.6% |
| socks | 2 | 0 | 2 | 0.0% |
| trojan | 1 | 1 | 0 | 100.0% |
| vless | 736 | 401 | 335 | 54.5% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 1007 |
| test_one_timeout:15.0s | 70 |
| 204:ProxyError | 14 |
| speed:TimeoutError | 8 |
| 204:TimeoutError | 3 |
| 204:ClientOSError | 2 |
| geo:ProxyError | 2 |
| speed:ClientOSError | 1 |
| speed:ProxyError | 1 |
| speed:ProxyConnectionError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4170 |
| TimeoutError | 3115 |
| ConnectionRefusedError | 857 |
| OSError | 279 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.692 | observe | 617 | 0.613 | 1995 |
| mheidari-all | 0.576 | observe | 1567 | 0.496 | 21367 |
| Surfboard-tg-mixed | 0.569 | observe | 43 | 0.488 | 6374 |
| ermaozi-get_subscribe | 0.406 | observe | 7 | 0.714 | 534 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 8912 |
| tg-oneclickvpnkeys | 0.313 | observe | 2 | 1.0 | 44 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4862 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 3817 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-DarkVPNpro | 0.0 | disable-candidate | 0 | None | 2 | 0 |
| zhangkai | 0.024 | downweight | 51 | 0.0 | 0 | 138 |
| tg-prrofile_purple | 0.095 | observe | 3 | 0.0 | 0 | 127 |
| tg-LonUp_M | 0.109 | observe | 2 | 0.0 | 0 | 138 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 8 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-DarkVPNpro | 0.0 | 0 | None | 2 | 连续死亡次数 >= 2 |
| downweight | zhangkai | 0.024 | 51 | 0.0 | 0 | 已测数量 >= 5 且评分偏低 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.0 | 0 | 2 | 2 |
| tg-prrofile_purple | 0.0 | 0 | 3 | 3 |
| zhangkai | 0.0 | 0 | 51 | 51 |
| Surfboard-tg-mixed | 0.488 | 21 | 22 | 43 |
| mheidari-all | 0.496 | 777 | 790 | 1567 |
| Au1rxx-base64 | 0.613 | 378 | 239 | 617 |
| ermaozi-get_subscribe | 0.714 | 5 | 2 | 7 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| tg-oneclickvpnkeys | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 21367 | yes | 6.85 | 0 |
| SoliSpirit-all | 8909 | yes | 6.02 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.72 | 0 |
| Surfboard-tg-mixed | 6374 | yes | 5.75 | 0 |
| 10ium-ScrapeCategorize-Vless | 4862 | yes | 4.35 | 0 |
| mahdibland-V2RayAggregator | 4445 | yes | 1.54 | 0 |
| barry-far-vless | 4000 | yes | 5.54 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 4.43 | 0 |
| Surfboard-tg-vless | 3817 | yes | 5.34 | 0 |
| Au1rxx-base64 | 1995 | yes | 1.7 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| http | 0.073 |
| socks | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 1018 |
| test_one_timeout | 70 |
| 204 | 19 |
| geo | 2 |
