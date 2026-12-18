# AutoNodes 每日报告

生成时间：2026-12-18 13:06:20

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 3/83 |
| 原始节点数 | 80180 |
| 去重后节点数 | 29163 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1042 |
| verified 输出数 | 123 |
| global 输出数 | 300 |
| all 输出数 | 29163 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 24.9 |
| fetch | 8.7 |
| generate | 12.1 |
| geo | 1.6 |
| probe | 86.6 |
| real_test | 96.5 |
| tcp | 60.1 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| hysteria2 | 10 | 7 | 3 | 70.0% |
| shadowsocks | 860 | 815 | 45 | 94.8% |
| trojan | 1 | 0 | 1 | 0.0% |
| vless | 260 | 219 | 41 | 84.2% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 72 |
| 204:TimeoutError | 9 |
| speed:TimeoutError | 3 |
| 204:ProxyError | 2 |
| speed:ClientOSError | 2 |
| latency-too-low:17.2ms | 1 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4899 |
| TimeoutError | 3284 |
| ConnectionRefusedError | 854 |
| OSError | 236 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 626 | 0.981 | 1985 |
| Surfboard-tg-mixed | 0.997 | prefer | 34 | 0.941 | 8027 |
| mheidari-all | 0.916 | prefer | 461 | 0.837 | 15837 |
| ermaozi | 0.603 | observe | 9 | 1.0 | 471 |
| xiaoji235-airport-v2ray-all | 0.335 | observe | 1 | 1.0 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4845 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3991 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 12833 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4894 |
| barry-far-vless | 0.255 | observe | 0 | None | 5187 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.0 | disable-candidate | 0 | None | 2 | 0 |
| chromego_merge | 0.146 | observe | 1 | 0.0 | 0 | 454 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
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
| disable | tg-Hope_Net | 0.0 | 0 | None | 2 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| chromego_merge | 0.0 | 0 | 1 | 1 |
| mheidari-all | 0.837 | 386 | 75 | 461 |
| Surfboard-tg-mixed | 0.941 | 32 | 2 | 34 |
| Au1rxx-base64 | 0.981 | 614 | 12 | 626 |
| xiaoji235-airport-v2ray-all | 1.0 | 1 | 0 | 1 |
| ermaozi | 1.0 | 9 | 0 | 9 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15837 | yes | 4.98 | 0 |
| SoliSpirit-all | 12833 | yes | 4.6 | 0 |
| Surfboard-tg-mixed | 8027 | yes | 3.47 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 4.16 | 0 |
| barry-far-vless | 5187 | yes | 3.13 | 0 |
| Surfboard-tg-vless | 4894 | yes | 3.65 | 0 |
| 10ium-ScrapeCategorize-Vless | 4845 | yes | 3.29 | 0 |
| mahdibland-V2RayAggregator | 4526 | yes | 2.98 | 0 |
| MatinGhanbari-all-sub | 3991 | yes | 3.71 | 0 |
| Au1rxx-base64 | 1985 | yes | 0.69 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| trojan | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 72 |
| 204 | 11 |
| speed | 5 |
| latency-too-low | 1 |
| geo | 1 |
