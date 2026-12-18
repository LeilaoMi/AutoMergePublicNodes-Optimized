# AutoNodes 每日报告

生成时间：2026-12-18 05:42:55

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/87 |
| 清理建议：禁用/降权 | 0/0 |
| 清理建议：优先/观察 | 3/84 |
| 原始节点数 | 79435 |
| 去重后节点数 | 28530 |
| TCP 可达数 | 3000 |
| 真测通过数 | 921 |
| verified 输出数 | 60 |
| global 输出数 | 300 |
| all 输出数 | 28530 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 35.5 |
| fetch | 5.4 |
| generate | 9.0 |
| geo | 1.4 |
| probe | 71.0 |
| real_test | 95.2 |
| tcp | 56.2 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| hysteria2 | 9 | 8 | 1 | 88.9% |
| shadowsocks | 720 | 687 | 33 | 95.4% |
| trojan | 26 | 24 | 2 | 92.3% |
| vless | 230 | 202 | 28 | 87.8% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 40 |
| speed:TimeoutError | 8 |
| geo:ClientOSError | 6 |
| cn-block:ClientOSError | 3 |
| cn-block:ProxyError | 2 |
| cn-block:TimeoutError | 2 |
| 204:ClientOSError | 1 |
| 204:TimeoutError | 1 |
| speed:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3942 |
| TimeoutError | 3362 |
| ConnectionRefusedError | 934 |
| OSError | 375 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 545 | 0.963 | 1955 |
| Surfboard-tg-mixed | 1.0 | prefer | 31 | 0.968 | 8141 |
| mheidari-all | 0.973 | prefer | 392 | 0.895 | 15275 |
| tg-Farah_VPN | 0.514 | observe | 10 | 0.8 | 197 |
| ermaozi | 0.458 | observe | 5 | 1.0 | 464 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 12670 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4675 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3996 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4977 |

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
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 9 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-Farah_VPN | 0.8 | 8 | 2 | 10 |
| mheidari-all | 0.895 | 351 | 41 | 392 |
| Au1rxx-base64 | 0.963 | 525 | 20 | 545 |
| Surfboard-tg-mixed | 0.968 | 30 | 1 | 31 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 5 | 0 | 5 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15275 | yes | 4.3 | 0 |
| SoliSpirit-all | 12670 | yes | 3.95 | 0 |
| Surfboard-tg-mixed | 8141 | yes | 3.67 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 1.37 | 0 |
| barry-far-vless | 5181 | yes | 2.61 | 0 |
| Surfboard-tg-vless | 4977 | yes | 2.81 | 0 |
| 10ium-ScrapeCategorize-Vless | 4675 | yes | 3.5 | 0 |
| mahdibland-V2RayAggregator | 4526 | yes | 2.38 | 0 |
| MatinGhanbari-all-sub | 3996 | yes | 2.68 | 0 |
| Au1rxx-base64 | 1955 | yes | 0.38 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 40 |
| speed | 9 |
| cn-block | 7 |
| geo | 6 |
| 204 | 2 |
