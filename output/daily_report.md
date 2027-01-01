# AutoNodes 每日报告

生成时间：2027-01-01 07:20:56

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/86 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 5/81 |
| 原始节点数 | 75339 |
| 去重后节点数 | 28304 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1445 |
| verified 输出数 | 52 |
| global 输出数 | 300 |
| all 输出数 | 28304 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 29.2 |
| fetch | 6.3 |
| generate | 11.1 |
| geo | 1.5 |
| probe | 82.3 |
| real_test | 112.3 |
| tcp | 63.8 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| http | 68 | 67 | 1 | 98.5% |
| hysteria2 | 4 | 2 | 2 | 50.0% |
| shadowsocks | 1231 | 1189 | 42 | 96.6% |
| socks | 3 | 3 | 0 | 100.0% |
| trojan | 7 | 4 | 3 | 57.1% |
| vless | 187 | 179 | 8 | 95.7% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 45 |
| 204:ProxyError | 5 |
| geo:ClientOSError | 2 |
| 204:TimeoutError | 2 |
| 204:ClientOSError | 1 |
| speed:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 5098 |
| TimeoutError | 2886 |
| ConnectionRefusedError | 764 |
| OSError | 240 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| mheidari-all | 1.0 | prefer | 1221 | 0.965 | 18745 |
| Au1rxx-base64 | 1.0 | prefer | 133 | 0.992 | 1995 |
| zhangkai | 0.98 | prefer | 63 | 0.984 | 264 |
| Surfboard-tg-mixed | 0.966 | prefer | 42 | 0.905 | 6588 |
| Surfboard-tg-vless | 0.913 | prefer | 22 | 0.864 | 4077 |
| ermaozi-get_subscribe | 0.663 | observe | 15 | 0.8 | 557 |
| 10ium-ScrapeCategorize-Vless | 0.335 | observe | 1 | 1.0 | 4935 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 8607 |
| peasoft-NoMoreWalls | 0.262 | observe | 1 | 1.0 | 175 |
| tg-LonUp_M | 0.26 | observe | 1 | 1.0 | 118 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-DarkVPNpro | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 8 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-V2RayRootFree | 0.175 | observe | 0 | None | 0 | 8 |
| tg-freeiranianv2rey | 0.175 | observe | 0 | None | 0 | 9 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| ninja-vless | 0.0 | 0 | 1 | 1 |
| ermaozi-get_subscribe | 0.8 | 12 | 3 | 15 |
| Surfboard-tg-vless | 0.864 | 19 | 3 | 22 |
| Surfboard-tg-mixed | 0.905 | 38 | 4 | 42 |
| mheidari-all | 0.965 | 1178 | 43 | 1221 |
| zhangkai | 0.984 | 62 | 1 | 63 |
| Au1rxx-base64 | 0.992 | 132 | 1 | 133 |
| peasoft-NoMoreWalls | 1.0 | 1 | 0 | 1 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 18745 | yes | 5.14 | 0 |
| SoliSpirit-all | 8607 | yes | 3.36 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.5 | 0 |
| Surfboard-tg-mixed | 6588 | yes | 4.59 | 0 |
| 10ium-ScrapeCategorize-Vless | 4935 | yes | 4.23 | 0 |
| mahdibland-V2RayAggregator | 4445 | yes | 3.01 | 0 |
| barry-far-vless | 4110 | yes | 3.14 | 0 |
| Surfboard-tg-vless | 4077 | yes | 4.37 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 4.43 | 0 |
| Au1rxx-base64 | 1995 | yes | 0.67 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 45 |
| 204 | 8 |
| geo | 2 |
| speed | 1 |
