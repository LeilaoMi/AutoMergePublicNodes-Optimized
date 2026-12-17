# AutoNodes 每日报告

生成时间：2026-12-17 06:12:42

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 80038 |
| 去重后节点数 | 28602 |
| TCP 可达数 | 3000 |
| 真测通过数 | 862 |
| verified 输出数 | 87 |
| global 输出数 | 300 |
| all 输出数 | 28602 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 7.5 |
| fetch | 5.3 |
| generate | 8.9 |
| geo | 1.4 |
| probe | 67.3 |
| real_test | 112.2 |
| tcp | 69.2 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 12 | 10 | 2 | 83.3% |
| shadowsocks | 707 | 650 | 57 | 91.9% |
| trojan | 20 | 18 | 2 | 90.0% |
| vless | 281 | 184 | 97 | 65.5% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 101 |
| 204:ProxyError | 17 |
| speed:TimeoutError | 10 |
| 204:TimeoutError | 8 |
| speed:ClientOSError | 5 |
| cn-block:ClientOSError | 5 |
| cn-block:TimeoutError | 3 |
| 204:ClientOSError | 2 |
| geo:ClientOSError | 2 |
| cn-block:ProxyError | 2 |
| geo:TimeoutError | 2 |
| geo:ProxyError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3810 |
| TimeoutError | 3484 |
| ConnectionRefusedError | 950 |
| OSError | 366 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 362 | 0.945 | 1919 |
| Surfboard-tg-mixed | 0.892 | prefer | 323 | 0.814 | 8219 |
| mheidari-all | 0.845 | prefer | 334 | 0.766 | 15579 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4848 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3993 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12451 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 5094 |
| barry-far-vless | 0.255 | observe | 0 | None | 5372 |
| mahdibland-V2RayAggregator | 0.255 | observe | 0 | None | 4578 |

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
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 8 |
| tg-V2RayRootFree | 0.175 | observe | 0 | None | 0 | 8 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| mheidari-all | 0.766 | 256 | 78 | 334 |
| Surfboard-tg-mixed | 0.814 | 263 | 60 | 323 |
| Au1rxx-base64 | 0.945 | 342 | 20 | 362 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15579 | yes | 4.33 | 0 |
| SoliSpirit-all | 12451 | yes | 3.97 | 0 |
| Surfboard-tg-mixed | 8219 | yes | 3.7 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.44 | 0 |
| barry-far-vless | 5372 | yes | 2.64 | 0 |
| Surfboard-tg-vless | 5094 | yes | 2.99 | 0 |
| 10ium-ScrapeCategorize-Vless | 4848 | yes | 2.8 | 0 |
| mahdibland-V2RayAggregator | 4578 | yes | 2.39 | 0 |
| MatinGhanbari-all-sub | 3993 | yes | 2.85 | 0 |
| Au1rxx-base64 | 1919 | yes | 2.34 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| output_guard_preserved | output shrink guard preserved previous files |

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 101 |
| 204 | 27 |
| speed | 15 |
| cn-block | 10 |
| geo | 5 |
