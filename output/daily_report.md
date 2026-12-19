# AutoNodes 每日报告

生成时间：2026-12-19 05:33:31

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/87 |
| 清理建议：禁用/降权 | 1/0 |
| 清理建议：优先/观察 | 4/82 |
| 原始节点数 | 79929 |
| 去重后节点数 | 28804 |
| TCP 可达数 | 3000 |
| 真测通过数 | 625 |
| verified 输出数 | 71 |
| global 输出数 | 300 |
| all 输出数 | 28804 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 24.2 |
| fetch | 9.3 |
| generate | 15.5 |
| geo | 1.7 |
| probe | 105.1 |
| real_test | 85.7 |
| tcp | 57.1 |
| write_verified | 0.1 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 1 | 1 | 0 | 100.0% |
| hysteria2 | 17 | 17 | 0 | 100.0% |
| shadowsocks | 169 | 163 | 6 | 96.4% |
| socks | 1 | 0 | 1 | 0.0% |
| vless | 551 | 444 | 107 | 80.6% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| test_one_timeout:15.0s | 60 |
| speed:ClientOSError | 21 |
| speed:TimeoutError | 7 |
| 204:TimeoutError | 7 |
| 204:ProxyError | 6 |
| 204:ClientOSError | 6 |
| geo:ClientOSError | 3 |
| speed:ProxyError | 1 |
| latency-too-low:25.5ms | 1 |
| geo:status | 1 |
| speed:status | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3912 |
| TimeoutError | 3516 |
| ConnectionRefusedError | 910 |
| OSError | 241 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 1.0 | prefer | 239 | 0.958 | 1989 |
| Surfboard-tg-mixed | 1.0 | prefer | 68 | 0.985 | 8022 |
| ermaozi | 0.972 | prefer | 20 | 1.0 | 444 |
| mheidari-all | 0.825 | prefer | 402 | 0.746 | 15298 |
| tg-LonUp_M | 0.406 | observe | 4 | 1.0 | 144 |
| SoliSpirit-all | 0.335 | observe | 1 | 1.0 | 13221 |
| ninja-vless | 0.325 | observe | 1 | 1.0 | 1757 |
| Pawdroid | 0.312 | observe | 2 | 1.0 | 20 |
| xiaoji235-airport-v2ray-all | 0.287 | observe | 2 | 0.5 | 6732 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4845 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| tg-Hope_Net | 0.0 | disable-candidate | 0 | None | 4 | 0 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 11 |
| tg-GrizzlyVPN | 0.175 | observe | 0 | None | 0 | 1 |
| tg-ISVvpn | 0.175 | observe | 0 | None | 0 | 9 |
| tg-ShadowsocksM | 0.175 | observe | 0 | None | 0 | 8 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | tg-Hope_Net | 0.0 | 0 | None | 4 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.5 | 1 | 1 | 2 |
| mheidari-all | 0.746 | 300 | 102 | 402 |
| Au1rxx-base64 | 0.958 | 229 | 10 | 239 |
| Surfboard-tg-mixed | 0.985 | 67 | 1 | 68 |
| SoliSpirit-all | 1.0 | 1 | 0 | 1 |
| ninja-vless | 1.0 | 1 | 0 | 1 |
| Pawdroid | 1.0 | 2 | 0 | 2 |
| tg-LonUp_M | 1.0 | 4 | 0 | 4 |
| ermaozi | 1.0 | 20 | 0 | 20 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 15298 | yes | 5.87 | 0 |
| SoliSpirit-all | 13221 | yes | 7.03 | 0 |
| Surfboard-tg-mixed | 8022 | yes | 4.47 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 5.7 | 0 |
| barry-far-vless | 5072 | yes | 4.68 | 0 |
| Surfboard-tg-vless | 4863 | yes | 5.28 | 0 |
| 10ium-ScrapeCategorize-Vless | 4845 | yes | 4.93 | 0 |
| mahdibland-V2RayAggregator | 4601 | yes | 4.07 | 0 |
| MatinGhanbari-all-sub | 3995 | yes | 5.07 | 0 |
| Au1rxx-base64 | 1989 | yes | 3.71 | 0 |

## 趋势报警

| 类型 | 信息 |
| --- | --- |
| real_ok_drop_50pct | real-test ok dropped from 1370 to 625 |

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| socks | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| test_one_timeout | 60 |
| speed | 30 |
| 204 | 19 |
| geo | 4 |
| latency-too-low | 1 |
