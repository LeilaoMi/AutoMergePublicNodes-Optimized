# AutoNodes 每日报告

生成时间：2026-12-18 11:55:22

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 80175 |
| 去重后节点数 | 29089 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1306 |
| verified 输出数 | 71 |
| global 输出数 | 300 |
| all 输出数 | 29089 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 26.9 |
| fetch | 7.6 |
| generate | 10.1 |
| geo | 1.5 |
| probe | 79.7 |
| real_test | 115.8 |
| tcp | 60.3 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 18 | 15 | 3 | 83.3% |
| shadowsocks | 1095 | 1022 | 73 | 93.3% |
| trojan | 18 | 17 | 1 | 94.4% |
| vless | 270 | 252 | 18 | 93.3% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 75 |
| speed:TimeoutError | 9 |
| 204:TimeoutError | 4 |
| 204:ProxyError | 2 |
| speed:ClientOSError | 2 |
| 204:ClientOSError | 1 |
| speed:ClientPayloadError | 1 |
| geo:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4566 |
| TimeoutError | 3430 |
| ConnectionRefusedError | 909 |
| OSError | 242 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 644 | 0.97 | 1984 |
| mheidari-all | 1.0 | prefer | 404 | 0.928 | 15837 |
| Surfboard-tg-mixed | 0.944 | prefer | 350 | 0.866 | 8027 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| chromego_merge | 0.273 | observe | 1 | 1.0 | 454 |
| tg-Farah_VPN | 0.263 | observe | 1 | 1.0 | 198 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4845 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3991 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12832 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4894 |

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
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 9 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.866 | 303 | 47 | 350 |
| mheidari-all | 0.928 | 375 | 29 | 404 |
| Au1rxx-base64 | 0.97 | 625 | 19 | 644 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| tg-Farah_VPN | 1.0 | 1 | 0 | 1 |
| chromego_merge | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15837 | yes | 4.87 | 0 |
| SoliSpirit-all | 12832 | yes | 4.28 | 0 |
| Surfboard-tg-mixed | 8027 | yes | 4.02 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.75 | 0 |
| barry-far-vless | 5187 | yes | 3.18 | 0 |
| Surfboard-tg-vless | 4894 | yes | 4.47 | 0 |
| 10ium-ScrapeCategorize-Vless | 4845 | yes | 1.89 | 0 |
| mahdibland-V2RayAggregator | 4526 | yes | 0.42 | 0 |
| MatinGhanbari-all-sub | 3991 | yes | 3.03 | 0 |
| Au1rxx-base64 | 1984 | yes | 1.03 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 75 |
| speed | 12 |
| 204 | 7 |
| geo | 1 |
