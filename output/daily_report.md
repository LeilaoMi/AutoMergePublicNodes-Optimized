# AutoNodes 每日报告

生成时间：2026-12-17 22:00:10

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 79983 |
| 去重后节点数 | 28402 |
| TCP 可达数 | 3000 |
| 真测通过数 | 699 |
| verified 输出数 | 77 |
| global 输出数 | 300 |
| all 输出数 | 28402 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 25.4 |
| fetch | 5.1 |
| generate | 9.3 |
| geo | 1.4 |
| probe | 72.1 |
| real_test | 82.5 |
| tcp | 55.9 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 4 | 4 | 0 | 100.0% |
| hysteria2 | 20 | 18 | 2 | 90.0% |
| shadowsocks | 529 | 499 | 30 | 94.3% |
| trojan | 18 | 16 | 2 | 88.9% |
| vless | 190 | 162 | 28 | 85.3% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 43 |
| 204:ClientOSError | 5 |
| cn-block:TimeoutError | 4 |
| speed:TimeoutError | 4 |
| 204:TimeoutError | 3 |
| cn-block:ProxyError | 1 |
| geo:TimeoutError | 1 |
| cn-block:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3640 |
| TimeoutError | 3580 |
| ConnectionRefusedError | 996 |
| OSError | 366 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 429 | 0.956 | 1950 |
| mheidari-all | 0.947 | prefer | 299 | 0.87 | 15346 |
| Surfboard-tg-mixed | 0.924 | prefer | 30 | 0.867 | 8208 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| tg-LonUp_M | 0.317 | observe | 2 | 1.0 | 132 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4675 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12815 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5081 |
| barry-far-vless | 0.255 | observe | 0 | None | 5287 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.025 | observe | 0 | None | 1 | 0 |
| tg-proxy_kafee | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 12 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.867 | 26 | 4 | 30 |
| mheidari-all | 0.87 | 260 | 39 | 299 |
| Au1rxx-base64 | 0.956 | 410 | 19 | 429 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| tg-LonUp_M | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15346 | yes | 4.34 | 0 |
| SoliSpirit-all | 12815 | yes | 4.0 | 0 |
| Surfboard-tg-mixed | 8208 | yes | 3.08 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.55 | 0 |
| barry-far-vless | 5287 | yes | 2.82 | 0 |
| Surfboard-tg-vless | 5081 | yes | 3.21 | 0 |
| 10ium-ScrapeCategorize-Vless | 4675 | yes | 2.68 | 0 |
| mahdibland-V2RayAggregator | 4595 | yes | 2.52 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 2.88 | 0 |
| Au1rxx-base64 | 1950 | yes | 0.19 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 43 |
| 204 | 8 |
| cn-block | 6 |
| speed | 4 |
| geo | 1 |
