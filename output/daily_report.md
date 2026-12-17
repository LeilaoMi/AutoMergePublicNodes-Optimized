# AutoNodes 每日报告

生成时间：2026-12-17 19:47:03

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 79866 |
| 去重后节点数 | 28357 |
| TCP 可达数 | 3000 |
| 真测通过数 | 871 |
| verified 输出数 | 77 |
| global 输出数 | 300 |
| all 输出数 | 28357 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 32.5 |
| fetch | 9.1 |
| generate | 12.6 |
| geo | 1.6 |
| probe | 93.0 |
| real_test | 122.0 |
| tcp | 60.8 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 13 | 11 | 2 | 84.6% |
| shadowsocks | 745 | 656 | 89 | 88.1% |
| socks | 1 | 1 | 0 | 100.0% |
| trojan | 17 | 17 | 0 | 100.0% |
| vless | 236 | 186 | 50 | 78.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 83 |
| speed:TimeoutError | 23 |
| 204:ProxyError | 7 |
| cn-block:TimeoutError | 6 |
| 204:TimeoutError | 5 |
| cn-block:ClientOSError | 5 |
| 204:ClientOSError | 4 |
| speed:ClientOSError | 4 |
| cn-block:ProxyError | 2 |
| geo:TimeoutError | 1 |
| speed:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4808 |
| TimeoutError | 3402 |
| ConnectionRefusedError | 883 |
| OSError | 236 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 450 | 0.938 | 1947 |
| mheidari-all | 0.921 | prefer | 206 | 0.845 | 15346 |
| Surfboard-tg-mixed | 0.85 | prefer | 354 | 0.771 | 8208 |
| xiaoji235-airport-v2ray-all | 0.391 | observe | 2 | 1.0 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4675 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12724 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5081 |
| barry-far-vless | 0.255 | observe | 0 | None | 5287 |
| mahdibland-V2RayAggregator | 0.255 | observe | 0 | None | 4595 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.025 | observe | 0 | None | 1 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 12 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 8 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.771 | 273 | 81 | 354 |
| mheidari-all | 0.845 | 174 | 32 | 206 |
| Au1rxx-base64 | 0.938 | 422 | 28 | 450 |
| xiaoji235-airport-v2ray-all | 1.0 | 2 | 0 | 2 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15346 | yes | 5.86 | 0 |
| SoliSpirit-all | 12724 | yes | 5.41 | 0 |
| Surfboard-tg-mixed | 8208 | yes | 5.02 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.33 | 0 |
| barry-far-vless | 5287 | yes | 4.08 | 0 |
| Surfboard-tg-vless | 5081 | yes | 3.9 | 0 |
| 10ium-ScrapeCategorize-Vless | 4675 | yes | 3.6 | 0 |
| mahdibland-V2RayAggregator | 4595 | yes | 3.3 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 3.69 | 0 |
| Au1rxx-base64 | 1947 | yes | 3.22 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 83 |
| speed | 28 |
| 204 | 16 |
| cn-block | 13 |
| geo | 1 |
