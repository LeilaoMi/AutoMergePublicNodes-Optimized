# AutoNodes 每日报告

生成时间：2026-12-27 22:33:32

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 85/89 |
| 清理建议：禁用/降权 | 2/0 |
| 清理建议：优先/观察 | 0/86 |
| 原始节点数 | 72390 |
| 去重后节点数 | 24326 |
| TCP 可达数 | 3000 |
| 真测通过数 | 885 |
| verified 输出数 | 3 |
| global 输出数 | 300 |
| all 输出数 | 24326 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 30.1 |
| fetch | 4.2 |
| generate | 7.8 |
| geo | 1.4 |
| probe | 68.2 |
| real_test | 125.2 |
| tcp | 53.3 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 2 | 2 | 0 | 100.0% |
| http | 1 | 0 | 1 | 0.0% |
| hysteria2 | 9 | 6 | 3 | 66.7% |
| shadowsocks | 681 | 308 | 373 | 45.2% |
| socks | 3 | 0 | 3 | 0.0% |
| trojan | 2 | 0 | 2 | 0.0% |
| vless | 1061 | 569 | 492 | 53.6% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 795 |
| test_one_timeout:15.0s | 47 |
| 204:TimeoutError | 8 |
| 204:ProxyError | 8 |
| speed:TimeoutError | 6 |
| geo:ProxyError | 4 |
| 204:ClientOSError | 2 |
| speed:ClientOSError | 2 |
| geo:TimeoutError | 1 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 3631 |
| TimeoutError | 2868 |
| ConnectionRefusedError | 778 |
| OSError | 246 |
| SSRFBlocked | 4 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Au1rxx-base64 | 0.633 | observe | 607 | 0.554 | 1996 |
| mheidari-all | 0.564 | observe | 1037 | 0.484 | 16221 |
| Surfboard-tg-mixed | 0.503 | observe | 109 | 0.422 | 7521 |
| tg-oneclickvpnkeys | 0.257 | observe | 1 | 1.0 | 43 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4893 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1996 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3997 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 8741 |
| barry-far-vless | 0.255 | observe | 0 | None | 4617 |
| ninja-vless | 0.245 | observe | 0 | None | 1757 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| moneyfly1-collectSub | 0.0 | disable-candidate | 0 | None | 12 | 0 |
| tg-ISVvpn | 0.0 | disable-candidate | 0 | None | 12 | 0 |
| chromego_merge | 0.025 | observe | 0 | None | 1 | 0 |
| ermaozi | 0.115 | observe | 3 | 0.0 | 0 | 630 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 4 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| disable | moneyfly1-collectSub | 0.0 | 0 | None | 12 | 连续死亡次数 >= 2 |
| disable | tg-ISVvpn | 0.0 | 0 | None | 12 | 连续死亡次数 >= 2 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| xiaoji235-airport-v2ray-all | 0.0 | 0 | 1 | 1 |
| Surfboard-tg-vless | 0.0 | 0 | 1 | 1 |
| ermaozi | 0.0 | 0 | 3 | 3 |
| Surfboard-tg-mixed | 0.422 | 46 | 63 | 109 |
| mheidari-all | 0.484 | 502 | 535 | 1037 |
| Au1rxx-base64 | 0.554 | 336 | 271 | 607 |
| tg-oneclickvpnkeys | 1.0 | 1 | 0 | 1 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16221 | yes | 3.44 | 0 |
| SoliSpirit-all | 8741 | yes | 2.44 | 0 |
| Surfboard-tg-mixed | 7521 | yes | 3.56 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 2.64 | 0 |
| 10ium-ScrapeCategorize-Vless | 4893 | yes | 2.26 | 0 |
| barry-far-vless | 4617 | yes | 2.05 | 0 |
| Surfboard-tg-vless | 4465 | yes | 3.07 | 0 |
| MatinGhanbari-all-sub | 3997 | yes | 2.09 | 0 |
| Au1rxx-base64 | 1996 | yes | 0.37 | 0 |
| Au1rxx-clash | 1996 | yes | 1.33 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| trojan | 0.0 |
| http | 0.0 |
| socks | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 803 |
| test_one_timeout | 47 |
| 204 | 18 |
| geo | 6 |
