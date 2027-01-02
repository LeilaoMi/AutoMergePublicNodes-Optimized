# AutoNodes 每日报告

生成时间：2027-01-02 06:52:37

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 84/86 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 4/81 |
| 原始节点数 | 72177 |
| 去重后节点数 | 28516 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1493 |
| verified 输出数 | 36 |
| global 输出数 | 300 |
| all 输出数 | 28516 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 38.0 |
| fetch | 5.7 |
| generate | 12.1 |
| geo | 1.8 |
| probe | 85.7 |
| real_test | 124.4 |
| tcp | 65.2 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 2 | 0 | 100.0% |
| http | 48 | 48 | 0 | 100.0% |
| hysteria2 | 1 | 1 | 0 | 100.0% |
| shadowsocks | 620 | 607 | 13 | 97.9% |
| socks | 2 | 1 | 1 | 50.0% |
| trojan | 14 | 8 | 6 | 57.1% |
| vless | 854 | 826 | 28 | 96.7% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 32 |
| 204:TimeoutError | 5 |
| 204:ProxyError | 5 |
| speed:TimeoutError | 3 |
| speed:ProxyError | 1 |
| geo:ProxyError | 1 |
| geo:status | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 6406 |
| TimeoutError | 2631 |
| ConnectionRefusedError | 694 |
| OSError | 145 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 831 | 0.963 | 19097 |
| Au1rxx-base64 | 1.0 | prefer | 613 | 0.974 | 1995 |
| Surfboard-tg-mixed | 1.0 | prefer | 45 | 1.0 | 5130 |
| zhangkai | 0.984 | prefer | 44 | 1.0 | 138 |
| ermaozi-get_subscribe | 0.495 | observe | 6 | 1.0 | 464 |
| tg-oneclickvpnkeys | 0.257 | observe | 1 | 1.0 | 55 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4862 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3999 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 8183 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-DarkVPNpro | 0.0 | disable-candidate | 0 | None | 3 | 0 |
| tg-V2ray_Alpha | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 10 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-An0nymousTeam | 0.175 | observe | 0 | None | 0 | 12 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-DarkVPNpro | 0.0 | 0 | None | 3 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.963 | 800 | 31 | 831 |
| Au1rxx-base64 | 0.974 | 597 | 16 | 613 |
| tg-oneclickvpnkeys | 1.0 | 1 | 0 | 1 |
| ermaozi-get_subscribe | 1.0 | 6 | 0 | 6 |
| zhangkai | 1.0 | 44 | 0 | 44 |
| Surfboard-tg-mixed | 1.0 | 45 | 0 | 45 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 19097 | yes | 4.85 | 0 |
| SoliSpirit-all | 8183 | yes | 3.01 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.86 | 0 |
| Surfboard-tg-mixed | 5130 | yes | 3.67 | 0 |
| 10ium-ScrapeCategorize-Vless | 4862 | yes | 3.35 | 0 |
| mahdibland-V2RayAggregator | 4450 | yes | 2.81 | 0 |
| barry-far-vless | 4002 | yes | 3.13 | 0 |
| MatinGhanbari-all-sub | 3999 | yes | 3.19 | 0 |
| Surfboard-tg-vless | 3120 | yes | 3.56 | 0 |
| Au1rxx-base64 | 1995 | yes | 0.87 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 32 |
| 204 | 10 |
| speed | 4 |
| geo | 2 |
