# AutoMergePublicNodes-Optimized

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.12-blue)](requirements.txt)
[![节点更新](https://github.com/LeilaoMi/AutoMergePublicNodes-Optimized/actions/workflows/update.yml/badge.svg)](https://github.com/LeilaoMi/AutoMergePublicNodes-Optimized/actions/workflows/update.yml)

定时从公开订阅源收集节点，用 sing-box 逐个做真实代理连接测试，再用海内探针检查能否连上，最后输出可直接导入客户端的订阅（Clash / mihomo、v2rayN、sing-box 1.12+ 等）。cron 设为每 6 小时一次，但 GitHub Actions 定时调度存在平台延迟，实测中位间隔约 13 小时，通常每天更新 1 到 2 次。

> 仅供学习研究。公开节点来源不明、随时失效，可能记录流量，请勿用于登录重要账号或传输敏感信息，并自行评估合规风险。

---

## 怎么选订阅

| 你在哪 | 用哪个 | 说明 |
|---|---|---|
| **海内** | `verified` | 海外真测通过，并且海内探针能和节点端口完成 TCP 握手。数量通常少于 global，但最有希望直接能用 |
| 海外，或 verified 不够用 | `global` | 海外真测通过即可（含跳过百度复测通过的节点），默认最多 300 个，按综合评分排序。不保证海内能连上 |
| 想自己测 | `all`（在 `data` 分支） | 去重后的全量候选池（规模随来源波动，数万级），**未经测试** |

每个档位都有四种格式：`.yaml`（Clash / mihomo）、`.txt`（Base64，v2rayN / v2rayNG / Shadowrocket）、`.json`（sing-box 1.12+ / Karing）、`.urls`（明文链接，每行一个）。发布前会过一遍真实客户端校验：`sing-box check` + `run` 启动冒烟与 `mihomo -t`（CI 固定 sing-box v1.14.9、mihomo v1.19.35）。低于 1.12 的 sing-box 内核无法导入 `.json`，请改用 `.yaml` 或 `.txt`。

### 订阅地址

jsDelivr（海内通常更快）：

```text
https://cdn.jsdelivr.net/gh/LeilaoMi/AutoMergePublicNodes-Optimized@main/output/verified.yaml
https://cdn.jsdelivr.net/gh/LeilaoMi/AutoMergePublicNodes-Optimized@main/output/verified.txt
https://cdn.jsdelivr.net/gh/LeilaoMi/AutoMergePublicNodes-Optimized@main/output/verified.json
https://cdn.jsdelivr.net/gh/LeilaoMi/AutoMergePublicNodes-Optimized@main/output/global.yaml
https://cdn.jsdelivr.net/gh/LeilaoMi/AutoMergePublicNodes-Optimized@main/output/global.txt
https://cdn.jsdelivr.net/gh/LeilaoMi/AutoMergePublicNodes-Optimized@main/output/global.json
https://cdn.jsdelivr.net/gh/LeilaoMi/AutoMergePublicNodes-Optimized@data/output/all.yaml
https://cdn.jsdelivr.net/gh/LeilaoMi/AutoMergePublicNodes-Optimized@data/output/all.txt
```

GitHub Raw（jsDelivr 不可用时）：

```text
https://raw.githubusercontent.com/LeilaoMi/AutoMergePublicNodes-Optimized/main/output/verified.yaml
https://raw.githubusercontent.com/LeilaoMi/AutoMergePublicNodes-Optimized/main/output/global.yaml
https://raw.githubusercontent.com/LeilaoMi/AutoMergePublicNodes-Optimized/data/output/all.yaml
```

> 文件名把 `verified` / `global` 换掉、扩展名换成需要的格式即可。另有按协议（`by_protocol/`）、按地区（`by_region/`）和每 100 个一块（`chunks/`）的拆分订阅，见 [输出文件](#输出文件)。订阅转换链接在 `output/*.converter.md`，第三方转换服务可能失效或记录订阅地址，能直接用本仓库文件就别转换。

### 在线筛选

👉 **[节点筛选页](https://leilaomi.github.io/AutoMergePublicNodes-Optimized/)**：在浏览器里按地区、协议、关键词筛选全量池（可设数量上限），标出每个节点的 CI 实测结果（国内可达 / 海外可用 + 延迟），可以只看 CI 实测通过或只看国内可达、按延迟排序，然后导出 Clash YAML、Base64 或 sing-box JSON，也能复制内容或 `data:` 链接。全量池依次从 jsDelivr / Statically / GitHub Raw 加载，CI 实测结果从 jsDelivr / GitHub Raw 加载，全部在本地计算，不经过任何服务器。

> 浏览器无法直接连接代理协议，所以页面不做测速，延迟数据来自最近一轮 CI。网页导出的 sing-box JSON 是精简配置（节点 + 选择器，`route.final` 指向选择器，流量默认走代理）；需要完整 DNS 与分流规则请用订阅文件。

👉 **[订阅源健康面板](https://leilaomi.github.io/AutoMergePublicNodes-Optimized/sources.html)**：各订阅源的抓取状态（节点数、大小、耗时、连续死亡计数）、健康概览和死源清单（连续死亡 ≥ 3 次），支持关键词 / 状态筛选与排序，并可一键复制建议禁用的源名称。数据来自 `output/source_audit.json`。

---

<!-- AUTONODES_STATS_START -->
## 当前运行状态

| 指标 | 数值 |
| --- | --- |
| 更新时间 | 2027-01-01 04:05（北京时间） |
| 订阅源（可用/总数） | 86/86 |
| 原始节点 → 去重后 | 78402 → 27969 |
| 送入测试 → 探活通过 → 真测通过 | 3000 → 2310 → 277 |
| 国内可达 / 不可达 / 未知 | 6 / 204 / 62 |
| 国内检查缓存命中 | 10 |
| **verified 输出** | 59 |
| **global 输出** | 277 |
| all 全量池 | 27969 |
| 本轮耗时 | 357.4 秒 |

> 输出保护：verified。完整报告见 `output/health_report.md`、`output/stats.json`。

### Top 节点评分

| 评分 | 协议 | 延迟(ms) | 来源 |
| --- | --- | --- | --- |
| 102.74 | vless | 185.0 | Au1rxx-base64 |
| 101.76 | vless | 224.2 | Au1rxx-base64 |
| 98.85 | shadowsocks | 175.0 | mheidari-all |
| 97.46 | vless | 159.1 | mheidari-all |
| 96.33 | vless | 292.8 | Au1rxx-base64 |

### Top 来源质量

| 来源 | 评分 | 测试数 | 建议 |
| --- | --- | --- | --- |
| 10ium-ScrapeCategorize-Vless | 0.255 | 0 | observe |
| Au1rxx-clash | 0.255 | 0 | observe |
| MatinGhanbari-all-sub | 0.255 | 0 | observe |
| SoliSpirit-all | 0.255 | 0 | observe |
| Surfboard-tg-vless | 0.255 | 0 | observe |

<!-- AUTONODES_STATS_END -->

---

## 工作原理

```text
订阅源
  → 抓取与解析（ss / ssr / vmess / vless / trojan / hysteria / hysteria2 / tuic / anytls / socks5 / http）
  → 指纹去重、GeoIP 国旗标记、无条件 SSRF 拦截（私网 / 回环 / 云元数据）
  → 质量预过滤（`config/filter_rules.yaml`）、TCP 预筛（DNS 解析后拦截内网与云元数据地址，连接时固定到已验证 IP）
  → 按协议与来源的历史通过率加权抽样，最多 3000 个送测（15% 名额留给历史数据少的来源）
  → 轻量探活：100 并发，只测 YouTube generate_204，4 秒超时
  → 完整真测：75 并发，每个请求 6 秒、每个节点总计 15 秒；cn-block 失败的节点跳过百度复测一次，通过只进 global
  → 综合评分排序                                  ──→ global（默认最多 300 个）
  → 海内检查：GlobalPing 探针 TCP 握手（带缓存）──→ verified（同样取 top_n）
```

### 完整真测测什么

通过 sing-box 本地起代理后依次请求：

| 目标 | 作用 | 不通过的后果 |
|---|---|---|
| YouTube / Google `generate_204` | 基本连通，3 次采样取中位数同时得到延迟和抖动（探活阶段只测一次 YouTube） | 淘汰 |
| `baidu.com/robots.txt` | 出口能否访问海内站点 | 不进 verified；会跳过该项复测一次，其余项通过则只进 global |
| Cloudflare `cdn-cgi/trace` | 出口国家 | 出口在海内（CN）或请求失败则淘汰 |
| Cloudflare 约 100 KB 下载 | 测速，8 秒内必须完整下载（至少 100,000 字节） | 淘汰 |
| Netflix / ChatGPT | 解锁情况，**只记录、不影响去留** | — |

延迟低于 30 ms（`--min-latency`）的节点会被当作异常（多为本机回环或假节点）剔除。明文 HTTP / SOCKS 代理（无 TLS）不进入 verified 和 global，all 里仍保留。

### 海内检查

海外 CI 测不出"从当地能不能连上"，所以对真测通过的节点，再让 [GlobalPing](https://globalping.io) 的探针向节点的 IP 和端口发起 TCP 握手（3 次，任一次成功即算可达）。

- **额度**：匿名每小时 250 次，GitHub Runner 的出口 IP 是共享的，额度可能已被别人用掉。程序先查 `/v1/limits` 剩余额度并预留 20 次，每轮最多新检查 200 个。
- **缓存**：结果存在 `data` 分支的 `china_cache.json`。可达结果 12 小时内复用，不可达 24 小时内复用，省下的额度用来检查排名更靠后的节点，几轮之后基本能覆盖全部真测通过的节点。
- **多样性限流**：每轮新检查的节点按端口（初始上限 max(2, 名额/5)）和网段（IPv4 /24、IPv6 /64，初始上限 max(3, 名额/20)）限流选取；供给不足时逐轮把上限翻倍放宽补满，所以头部端口实际占比可以超过 1/5（2026-12-29 用基线数据模拟下一轮，global 头部端口预计 127/300），限流是压集中度不是硬上限。候选数不超过名额时全部保留、不限流。真测通过池常被同端口批量节点占满，只按评分取前 200 会让其余端口长期测不到。global / verified 选池用同一套限流（只在前 3 倍名额的窗口内选，保质量下限），避免订阅被单一端口或网段占满、整段被封时全灭。
- **三种结果**：可达进 verified；不可达和未检查（未知）的都只进 global，未知不等于坏。
- **局限**：TCP 握手成功只说明 IP 和端口没被封，不能保证代理协议本身不被识别（比如按 SNI 或流量特征封锁）。

### 综合评分

排序用 `config/scoring.yaml` 的加权分数，满分 100，再加上稳定性奖励：

| 因子 | 权重 | 说明 |
|---|---:|---|
| 延迟 | 25 | 真测延迟 |
| 来源历史 | 20 | 上一轮 `stats.json` 的来源综合评分 `source_scores[name].score`（平滑通过率按测试量置信度加权 + 解析节点奖励 − 连续死亡惩罚）；缺少来源评分时回退到平滑通过率 |
| 抖动 | 15 | 同一节点多次采样的波动 |
| 协议历史 | 15 | 协议历史通过率（带平滑） |
| TCP | 10 | TCP 预筛延迟 |
| 速度 | 10 | 100 KB 下载速度 |
| 抗识别 | 5 | REALITY / uTLS / WS+TLS、443 端口等加分 |

连续通过 2 轮及以上的节点额外加分，加分等于连续轮数，最多 +5。另有三个预设模板可在本地用 `--scoring-rules` 切换：`scoring.low_latency.yaml`（偏速度）、`scoring.stability.yaml`（偏稳定）、`scoring.source_quality.yaml`（偏来源质量）。

### 防止输出突然缩水

- 本轮 verified 或 global 少于上一轮的一半时，保留上一轮的文件；最多连续保留 3 轮，避免节点真的变少时一直发布旧数据。
- 海内检查完全失败（GlobalPing 故障或额度耗尽）时，verified 会一直保留上一轮，不会把未经当地验证的节点当作 verified 发布。
- 真测全部失败时进入降级模式（`stats.json` 标记 `degraded_mode`）：verified 和 global 保留上一轮，不把未经真测的 TCP 可达节点当作已测节点发布；没有上一轮时该档位输出为空，`all.*` 仍保留全量池。

---

## 输出文件

`main` 分支 `output/` 下：

| 文件 | 内容 |
|---|---|
| `verified.{yaml,txt,json,urls}` | 海外真测通过 + 海内可达（取 `top_n`，默认 300 个以内） |
| `global.{yaml,txt,json,urls}` | 海外真测通过（含 cn-block 复测通过的节点），默认最多 300 个 |
| `by_protocol/{verified,global}_<协议>.txt` | 按协议拆分（Base64） |
| `by_region/<地区>.{txt,urls}` | 按地区拆分，基于 global，每轮重建 |
| `chunks/{verified,global}_<n>.txt` | 每 100 个节点一块（Base64） |
| `*.converter.md` | 常见订阅转换服务的转换链接 |
| `stats.json` | 本轮全部统计：各阶段数量和耗时、失败原因、协议和来源通过率 |
| `health_report.md` / `.json` | 健康检查（ok / warning / critical），含死源、低通过率协议与清理建议等告警 |
| `daily_report.md` | 给人看的每日摘要 |
| `source_scores.md`、`source_cleanup_suggestions.{md,json}`、`source_audit.json`、`source_discovery.json` | 订阅源评分、清理建议、审计结果、新源发现 |
| `source_discovery_log.json` | 长期发现日志：只在当轮有新源入库时新增一条记录（来源、各候选判定原因），保留最近 30 次 |
| `scoring_profiles.md` | 各评分模板对比 |
| `trend_history.json` | 最近 30 轮的趋势 |

`data` 分支 `output/` 下（每轮只保留一个提交，不积累历史）：

| 文件 | 内容 |
|---|---|
| `all.{yaml,txt,json,urls}` | 去重后的全量候选池（未测试） |
| `all.converter.md` | 全量池的订阅转换链接 |
| `geo_cache.json` | IP 归属地缓存 |
| `node_stability.json` | 节点跨轮稳定性 |
| `china_cache.json` | 海内检查缓存 |
| `score_details.json` | 每个节点的评分明细 |

---

## 自动运行

- **时间**：workflow `Update Nodes` 的 cron 配置为每 6 小时一次，但 GitHub Actions 的定时调度存在平台延迟，实测中位间隔约 13 小时，通常每天更新 1 到 2 次。一轮约 5 到 8 分钟。
- **手动运行**：`Actions → Update Nodes → Run workflow`，可调 `top_n`（默认 300，上限 1000）、`test_limit`（默认 3000，上限 5000）、`min_retain_ratio`（默认 0.5，0 为关闭缩水保护）。
- **每周自动发现新源**：`Actions → Discover Sources`，定时每周日 20:00 UTC（北京时间周一 04:00）运行。搜索 → 信誉 → 白名单 → 试抓净增量 → 抽样真测，全过才直推默认分支，单次最多 3 个、活跃源封顶 120 个。手动运行时 `dry_run` 默认开启，只评估不写盘。
- **只有 main 分支的运行会提交结果**，在其他分支手动运行只做测试，不会推送。
- 失败时自动开 Issue（`ci-failure` 标签），下一次成功后自动关闭。
- 每轮结束后刷新 jsDelivr 缓存。
- **PR / main 检查**：`CI` 跑 compileall、导入契约、配置校验、`ruff`、`basedpyright`、Python 与前端测试，并用真实 `all.yaml` 做客户端校验；`Security` 跑 gitleaks / semgrep / trivy / zizmor / dependency-review / lint。

---

## 本地运行

```bash
git clone https://github.com/LeilaoMi/AutoMergePublicNodes-Optimized.git
cd AutoMergePublicNodes-Optimized
pip install -r requirements.txt   # 依赖按哈希锁定，面向 Python 3.12 / Linux x86_64
# 把 sing-box（1.12+，CI 固定 v1.14.9）可执行文件放到仓库根目录，然后：
python main.py --top-n 100 --test-limit 500
```

常用参数：`--no-china-check`（跳过海内检查）、`--no-real-test`（只做 TCP 测试）、`--scoring-rules config/scoring.stability.yaml`（换评分模板）、`--all-output-mode light`（`all.*` 只写 txt/urls/converter）、`--singbox ./sing-box`（sing-box 路径）。完整参数见 `python main.py --help`。

检查命令：

```bash
pip install --only-binary=':all:' "ruff==0.17.7" "basedpyright==1.40.2"  # 静态检查工具（与 CI 固定版本一致），requirements.txt 不含它们
python -m unittest discover -s tests -v         # 全套 Python 单测
node --test tests/test_frontend_exports.mjs     # 前端导出测试
python -m ruff check .                          # 代码检查
python -m basedpyright                          # 类型检查
python tools/validate_config.py --sources config/sources.yaml --filter-rules config/filter_rules.yaml --scoring-rules 'config/scoring*.yaml'
python tools/validate_outputs.py --output-dir output --prefixes verified global --sing-box ./sing-box --mihomo ./mihomo   # 真实客户端校验（需 mihomo 1.19+）
python tools/doctor.py                          # 本地环境诊断
python tools/import_contract.py                 # 检查悬空 import
```

在 global 基础上本地再筛一遍：

```bash
python tools/local_filter.py --input output/global.urls --output-prefix local_verified --top-n 100
```

> 设置环境变量 `GLOBALPING_TOKEN` 可以用自己的 GlobalPing 账号额度（每小时 500 次，同账号所有 token 共用）。
>
> Clash 输出的 REALITY 节点默认开启 ML-KEM 并统一 chrome 指纹（兼容 Xray 26.9.8+）。主要连旧版 REALITY 服务端时，设置环境变量 `CLASH_REALITY_MLKEM=0` 恢复旧行为。

---

## 维护订阅源

订阅源在 `config/sources.yaml`。每轮开始前会审计所有源（`tools/audit_sources.py`），按 URL 继承连续死亡计数（换 URL 不继承旧计数；整轮抓取超时 `overall-timeout` 不计入死亡），连续 20 轮抓不到节点的源自动停用（`enabled: false`），禁用状态会写回 `config/sources.yaml` 并随产物一起提交。已停用或已从配置删除的源不再出现在健康报告的死源告警和清理建议里。新增源前建议确认：能访问、能解析出节点、和现有源相比有去重后的新增，大体量源设置 `max_nodes`。

清理建议默认只读，真要停用需要显式确认：

```bash
python tools/suggest_source_cleanup.py --output-dir output --sources config/sources.yaml \
  --apply --confirm-disable --only source-a,source-b
```

### 每周自动发现

`tools/discover_new_sources.py` 由 `discover-sources.yml` 每周跑一次，只在全部门槛通过时写入 `config/sources.yaml`：

- **候选来源**：GitHub Search API 3 组关键词，单次最多评估 15 个仓库/URL；只看非 fork、未归档、近 30 天有推送的公开仓库。仓库里没有合适的订阅文件时，会退到 README 里的白名单直链，链接指向的仓库也要过同一套信誉门槛。
- **仓库信誉**：`stars >= 3`，或者建库满 30 天（`stars < 3` 也可以）；建库不满 30 天且不足 3 星的直接拒绝。
- **链接白名单**：只收 `raw.githubusercontent.com`、`gist.githubusercontent.com`、`cdn.jsdelivr.net` 的 https 直链，拒绝带账号密码的链接、纯 IP、短链、非 ASCII 主机 / 路径、百分号编码 URL 和跨目录路径，并复用 `core/fetcher.py` 的 SSRF 与逐跳重定向校验。
- **去重**：跳过 `config/sources.yaml` 里已有的 URL，以及历史上被移除或停用过的 URL（从 `config/sources.yaml` 的提交历史重建，不依赖本地浅克隆）。历史超过回溯上限（默认 300 条提交）、读取失败或某个历史版本解析不了时本轮直接放弃，不用不完整的黑名单入库。查重按归一化口径（主机大小写、`:443` 这类默认端口不构成另一个源），与发现侧一致；带凭据（`user:pass@`）的 URL 按凭据区分——同主机同路径、不同凭据会取到不同订阅，不算重复。含日期模板（`%Y%m%d` 之类）的 URL 按原串比较：抓取前会展开成实际日期，`%Y` 与 `%y` 是两个不同主机。
- **验真**：至少解析出 15 个有效节点。池外新节点里，最多挑 40 个先解析确认是公网地址（域名同时把 server 钉到该 IP，避免 DNS 重绑定；TLS 的 `server_name` 与 WS 的 Host 不变），能确认的不足 10 个就不放行；再从这些已确认的节点里抽最多 12 个用 sing-box 真测，至少 3 个通过且通过率不低于 10%。
- **落库**：单次最多 3 个源，活跃源（`enabled != false`）封顶 120 个。新增条目带 `discovered: YYYY-MM-DD`，同时写 `output/source_discovery_log.json`（保留最近 30 次），写盘前必须通过 `tools/validate_config.py`。追加按 YAML 结构定位顶层 `sources` 列表的最后一个条目（块标量里的 `#` 行是值，不会被当注释），并在写入前核对已有条目逐条未变；`metadata` 下同名的 `sources` 键不会被误改。日志里的活跃源计数是**发现时的快照**：rebase 合入上游并发新增后，实际推送的活跃源可能比它多（推送前另有一道 120 上限检查）。本地 `--apply` 的写入顺序是「日志先落到临时文件 → 写配置 → 替换日志」，日志写不进去时不会动配置；替换失败要回滚时，也只在配置仍是本轮写出的版本时才回滚，否则保留人工改动并提示核对。

本地只评估不写盘（默认 dry run，在仓库根运行，池子读 `output/all.urls`，没有时退到 `output/global.urls`）：

```bash
python tools/discover_new_sources.py --singbox ./sing-box
```

确认结果后再加 `--apply` 才会写 `config/sources.yaml` 和长期日志 `output/source_discovery_log.json`。路径不在命令行传入：工具只读写这三个仓库内文件。

> `--repo` 默认是 `LeilaoMi/AutoMergePublicNodes-Optimized`。在 fork 或本地副本里跑时要显式传 `--repo <owner>/<repo>`，否则历史黑名单读的是上游仓库的提交历史，你自己删掉的源可能被重新加回来。

两类记录别混：

- `output/source_discovery_log.json`：长期日志，只在**有新源入库**时追加一条，跟配置一起提交。
- `output/source_discovery_report.json`：单次运行的完整报告（含每个候选的拒绝原因），每次运行都会生成，dry run 也有；本轮中止（历史读不全、没有池子快照、配置不是合法 UTF-8、sing-box 路径不可用等）时会写 `{"status": "error", "error": …}` 的失败报告，退出码仍非零。已被 `.gitignore` 排除，只在 Actions 运行的 artifact `source-discovery-report` 里查看。某一周零新增时，去那里看这一轮为什么没放进任何源。

---

## 项目结构

```text
main.py              主流程与命令行参数
core/
  fetcher.py         抓取订阅源（重试、CDN 回退、SSRF 与逐跳重定向校验）
  parser.py          协议解析与节点边界校验
  filtering.py       质量预过滤、SSRF 拦截
  path_safety.py     路径与命令参数收口
  sampling.py        按历史通过率加权抽样
  tester.py          sing-box 真测（轻量探活 + 完整测试 + 域名钉已验证 IP）
  scoring.py         综合评分
  _fingerprint_test.py  抗识别评分
  globalping.py      海内 TCP 检查与缓存
  geo.py             IP 归属地（ip-api.com，带缓存）
  generator.py       生成各格式订阅（Clash/mihomo、sing-box 1.12+、Base64、.urls、分块/协议/地区）
  stats.py           来源评分、趋势、稳定性
  discovery.py       新源发现的判定链（信誉 / 白名单 / 净增量 / 容量）
  report.py / readme_updater.py  健康报告、更新 README 状态区
tools/               审计与健康报告、源清理、每周新源发现、本地筛选、配置与客户端校验、诊断
config/              订阅源、过滤规则、评分模板
docs/                筛选页、源健康面板、客户端指南、资源与发布说明
tests/               Python 回归测试、前端导出测试与协议样例
.github/workflows/update.yml           定时更新节点（每 6 小时 cron）
.github/workflows/discover-sources.yml 每周自动发现新订阅源
.github/workflows/ci.yml               测试、静态检查与真实客户端校验
.github/workflows/security.yml         gitleaks / semgrep / trivy / zizmor / dependency-review / lint
```

---

## 关于 2026-10-16 的历史改写

为了给仓库瘦身（完整 clone 从约 1.5 GB 降到约 26 MB），`main` 分支的历史在 2026-10-16 被改写，删除了历史中所有 `output/` 产物，大文件此后发布在 `data` 分支。订阅地址（`@main`、`@data`）不受影响，但旧的 commit 链接已经失效。

如果你在此之前 fork 或 clone 过本仓库，请重新 fork，或在本地执行（会丢弃本地未提交的改动，请先备份）：

```bash
git fetch origin
git reset --hard origin/main
```

---

## 文档

- [客户端导入指南](docs/client-guide.md)
- [测速、转换和排障资源](docs/resources.md)
- [变更记录](CHANGELOG.md) · [版本说明](docs/releases/)

## 致谢

[sing-box](https://github.com/SagerNet/sing-box) · [GlobalPing](https://globalping.io) · 所有公开订阅源的维护者

## License

MIT
