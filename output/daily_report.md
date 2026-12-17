# AutoNodes 每日报告

生成时间：2026-12-17 13:16:55

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 80222 |
| 去重后节点数 | 28669 |
| TCP 可达数 | 3000 |
| 真测通过数 | 787 |
| verified 输出数 | 87 |
| global 输出数 | 300 |
| all 输出数 | 28669 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 33.1 |
| fetch | 8.9 |
| generate | 12.1 |
| geo | 1.6 |
| probe | 89.5 |
| real_test | 95.7 |
| tcp | 63.9 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 15 | 12 | 3 | 80.0% |
| shadowsocks | 691 | 612 | 79 | 88.6% |
| trojan | 21 | 18 | 3 | 85.7% |
| vless | 166 | 145 | 21 | 87.3% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 79 |
| speed:TimeoutError | 13 |
| cn-block:TimeoutError | 5 |
| 204:ClientOSError | 3 |
| cn-block:ClientOSError | 3 |
| speed:ClientOSError | 2 |
| 204:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 5224 |
| TimeoutError | 3242 |
| ConnectionRefusedError | 856 |
| OSError | 238 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 406 | 0.938 | 1940 |
| mheidari-all | 0.952 | prefer | 209 | 0.876 | 15579 |
| Surfboard-tg-mixed | 0.879 | prefer | 277 | 0.801 | 8333 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4675 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3994 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12615 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5152 |
| barry-far-vless | 0.255 | observe | 0 | None | 5307 |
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
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 12 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.801 | 222 | 55 | 277 |
| mheidari-all | 0.876 | 183 | 26 | 209 |
| Au1rxx-base64 | 0.938 | 381 | 25 | 406 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15579 | yes | 5.61 | 0 |
| SoliSpirit-all | 12615 | yes | 4.71 | 0 |
| Surfboard-tg-mixed | 8333 | yes | 5.16 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.6 | 0 |
| barry-far-vless | 5307 | yes | 3.64 | 0 |
| Surfboard-tg-vless | 5152 | yes | 4.88 | 0 |
| 10ium-ScrapeCategorize-Vless | 4675 | yes | 3.44 | 0 |
| mahdibland-V2RayAggregator | 4595 | yes | 2.51 | 0 |
| MatinGhanbari-all-sub | 3994 | yes | 4.41 | 0 |
| Au1rxx-base64 | 1940 | yes | 1.92 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 79 |
| speed | 15 |
| cn-block | 8 |
| 204 | 4 |
