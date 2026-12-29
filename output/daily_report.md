# AutoNodes 每日报告

生成时间：2026-12-29 09:54:03

## 摘要

| 指标 | 值 |
| --- | --- |
| 健康状态 | warning |
| 健康检查通过 | True |
| 健康源数量 | 86/86 |
| 清理建议：禁用/降权 | 0/1 |
| 清理建议：优先/观察 | 3/82 |
| 原始节点数 | 76784 |
| 去重后节点数 | 26614 |
| TCP 可达数 | 3000 |
| 真测通过数 | 1192 |
| verified 输出数 | 9 |
| global 输出数 | 300 |
| all 输出数 | 26614 |
| all 输出模式 | full |

## 阶段耗时

| 阶段 | 秒 |
| --- | --- |
| china_check | 27.7 |
| fetch | 6.6 |
| generate | 12.5 |
| geo | 1.6 |
| probe | 89.7 |
| real_test | 136.9 |
| tcp | 60.8 |
| write_verified | 0.0 |

## 协议通过率

| 协议 | 已测 | 通过 | 失败 | 通过率 |
| --- | --- | --- | --- | --- |
| anytls | 3 | 2 | 1 | 66.7% |
| http | 85 | 7 | 78 | 8.2% |
| hysteria2 | 9 | 6 | 3 | 66.7% |
| shadowsocks | 732 | 481 | 251 | 65.7% |
| socks | 1 | 0 | 1 | 0.0% |
| trojan | 2 | 1 | 1 | 50.0% |
| vless | 1017 | 695 | 322 | 68.3% |

## 主要真测错误

| 错误 | 数量 |
| --- | --- |
| speed:status | 603 |
| test_one_timeout:15.0s | 30 |
| speed:TimeoutError | 10 |
| 204:ProxyError | 5 |
| 204:TimeoutError | 3 |
| speed:ProxyError | 3 |
| speed:ClientOSError | 2 |
| geo:ClientOSError | 1 |

## TCP 预筛选错误

| 错误 | 数量 |
| --- | --- |
| ResolutionError | 4277 |
| TimeoutError | 2922 |
| ConnectionRefusedError | 781 |
| OSError | 157 |
| SSRFBlocked | 3 |

## 高评分订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 解析数 |
| --- | --- | --- | --- | --- | --- |
| Surfboard-tg-mixed | 0.767 | prefer | 46 | 0.696 | 7843 |
| mheidari-all | 0.76 | prefer | 1061 | 0.68 | 16921 |
| Au1rxx-base64 | 0.74 | prefer | 648 | 0.66 | 1995 |
| ermaozi-get_subscribe | 0.256 | observe | 9 | 0.333 | 563 |
| 10ium-ScrapeCategorize-Vless | 0.255 | observe | 0 | None | 4905 |
| Au1rxx-clash | 0.255 | observe | 0 | None | 1995 |
| MatinGhanbari-all-sub | 0.255 | observe | 0 | None | 3998 |
| SoliSpirit-all | 0.255 | observe | 0 | None | 9108 |
| Surfboard-tg-vless | 0.255 | observe | 0 | None | 4746 |
| barry-far-vless | 0.255 | observe | 0 | None | 4937 |

## 需关注订阅源

| 订阅源 | 评分 | 建议 | 已测 | 通过率 | 连续死亡 | 解析数 |
| --- | --- | --- | --- | --- | --- | --- |
| zhangkai | 0.074 | downweight | 77 | 0.052 | 0 | 264 |
| tg-V2SayFree | 0.129 | observe | 1 | 0.0 | 0 | 26 |
| tg-Farah_VPN | 0.135 | observe | 1 | 0.0 | 0 | 195 |
| Mr8AHAL | 0.175 | observe | 0 | None | 0 | 1 |
| ninja-hy2 | 0.175 | observe | 0 | None | 0 | 3 |
| ninja-tuic | 0.175 | observe | 0 | None | 0 | 1 |
| tg-Ahmedhamoomi_Servers | 0.175 | observe | 0 | None | 0 | 2 |
| tg-BESTFORBEST66 | 0.175 | observe | 0 | None | 0 | 8 |
| tg-DarkVPNpro | 0.175 | observe | 0 | None | 0 | 1 |
| tg-DirectVPN | 0.175 | observe | 0 | None | 0 | 12 |

## 订阅源清理建议

| 分类 | 订阅源 | 评分 | 已测 | 通过率 | 连续死亡 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| downweight | zhangkai | 0.074 | 77 | 0.052 | 0 | 已测数量 >= 5 且评分偏低 |

## 真测通过率较低的订阅源

| 订阅源 | 通过率 | 通过 | 失败 | 已测 |
| --- | --- | --- | --- | --- |
| tg-V2SayFree | 0.0 | 0 | 1 | 1 |
| tg-Farah_VPN | 0.0 | 0 | 1 | 1 |
| zhangkai | 0.052 | 4 | 73 | 77 |
| ermaozi-get_subscribe | 0.333 | 3 | 6 | 9 |
| tg-LonUp_M | 0.5 | 1 | 1 | 2 |
| peasoft-NoMoreWalls | 0.5 | 1 | 1 | 2 |
| ripaojiedian-freenode | 0.5 | 1 | 1 | 2 |
| Au1rxx-base64 | 0.66 | 428 | 220 | 648 |
| mheidari-all | 0.68 | 722 | 339 | 1061 |
| Surfboard-tg-mixed | 0.696 | 32 | 14 | 46 |

## 解析节点数较高的订阅源

| 订阅源 | 节点数 | 是否正常 | 耗时 | 连续死亡 |
| --- | --- | --- | --- | --- |
| mheidari-all | 16921 | yes | 5.38 | 0 |
| SoliSpirit-all | 9108 | yes | 4.26 | 0 |
| Surfboard-tg-mixed | 7843 | yes | 3.91 | 0 |
| xiaoji235-airport-v2ray-all | 6732 | yes | 4.86 | 0 |
| barry-far-vless | 4937 | yes | 3.47 | 0 |
| 10ium-ScrapeCategorize-Vless | 4905 | yes | 3.65 | 0 |
| Surfboard-tg-vless | 4746 | yes | 4.05 | 0 |
| mahdibland-V2RayAggregator | 4244 | yes | 3.19 | 0 |
| MatinGhanbari-all-sub | 3998 | yes | 3.33 | 0 |
| Au1rxx-base64 | 1995 | yes | 1.18 | 0 |

## 趋势报警

无趋势报警。

## 健康报警

### 低通过率协议
| 协议 | 通过率 |
| --- | --- |
| http | 0.082 |
| socks | 0.0 |

### 真测错误报警
| 错误 | 数量 |
| --- | --- |
| speed | 618 |
| test_one_timeout | 30 |
| 204 | 8 |
| geo | 1 |
