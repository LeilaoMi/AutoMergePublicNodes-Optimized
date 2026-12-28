# AutoNodes 每日报告

生成时间：2026-12-28 22:49:34

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/89 |
| 清理建议：禁用/降权 | 3/0 |
| 清理建议：优先/观察 | 0/86 |
| 原始节点数 | 73435 |
| 去重后节点数 | 24821 |
| TCP 可达数 | 3000 |
| 真测通过数 | 875 |
| verified 输出数 | 3 |
| global 输出数 | 300 |
| all 输出数 | 24821 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 30.5 |
| fetch | 5.4 |
| generate | 8.1 |
| geo | 25.4 |
| probe | 71.0 |
| real_test | 149.1 |
| tcp | 55.4 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| http | 2 | 0 | 2 | 0.0% |
| hysteria2 | 6 | 3 | 3 | 50.0% |
| shadowsocks | 560 | 277 | 283 | 49.5% |
| socks | 1 | 0 | 1 | 0.0% |
| trojan | 1 | 0 | 1 | 0.0% |
| vless | 1133 | 595 | 538 | 52.5% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 750 |
| test_one_timeout:15.0s | 67 |
| 204:ProxyError | 4 |
| geo:ProxyError | 2 |
| speed:ClientOSError | 2 |
| latency-too-low:25.4ms | 1 |
| speed:TimeoutError | 1 |
| 204:TimeoutError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4215 |
| TimeoutError | 2799 |
| ConnectionRefusedError | 700 |
| OSError | 355 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.643 | observe | 648 | 0.563 | 1995 |
| mheidari-all | 0.575 | observe | 984 | 0.495 | 16877 |
| Surfboard-tg-mixed | 0.424 | observe | 62 | 0.339 | 7430 |
| SoliSpirit-all | 0.287 | observe | 2 | 0.5 | 9032 |
| tg-OutlineReleasedKey | 0.257 | observe | 1 | 1.0 | 49 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4633 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3997 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4457 |
| barry-far-vless | 0.255 | observe | 0 | None | 4642 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| chromego_merge | 0.0 | disable-candidate | 0 | None | 3 | 0 |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 14 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 14 | 0 |
| tg-proxy_kafee | 0.025 | observe | 0 | None | 1 | 0 |
| tg-V2SayFree | 0.105 | observe | 2 | 0.0 | 0 | 26 |
| ermaozi | 0.114 | observe | 3 | 0.0 | 0 | 604 |
| tg-LonUp_M | 0.133 | observe | 1 | 0.0 | 0 | 130 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| Pawdroid | 0.175 | observe | 0 | None | 0 | 11 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 14 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 14 | 连续死亡次数 >= 2 |
| disable | chromego_merge | 0.0 | 0 | None | 3 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-LonUp_M | 0.0 | 0 | 1 | 1 |
| tg-V2SayFree | 0.0 | 0 | 2 | 2 |
| ermaozi | 0.0 | 0 | 3 | 3 |
| Surfboard-tg-mixed | 0.339 | 21 | 41 | 62 |
| mheidari-all | 0.495 | 487 | 497 | 984 |
| SoliSpirit-all | 0.5 | 1 | 1 | 2 |
| Au1rxx-base64 | 0.563 | 365 | 283 | 648 |
| tg-OutlineReleasedKey | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16877 | yes | 4.32 | 0 |
| SoliSpirit-all | 9032 | yes | 3.23 | 0 |
| Surfboard-tg-mixed | 7430 | yes | 3.9 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 3.43 | 0 |
| barry-far-vless | 4642 | yes | 2.88 | 0 |
| 10ium-ScrapeCategorize-Vless | 4633 | yes | 2.64 | 0 |
| Surfboard-tg-vless | 4457 | yes | 3.01 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 2.7 | 0 |
| Au1rxx-base64 | 1995 | yes | 0.09 | 0 |
| Au1rxx-clash | 1995 | yes | 2.23 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| http | 0.0 |
| trojan | 0.0 |
| socks | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 753 |
| test_one_timeout | 67 |
| 204 | 5 |
| geo | 2 |
| latency-too-low | 1 |
