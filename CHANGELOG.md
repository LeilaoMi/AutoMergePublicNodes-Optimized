# Changelog

本项目所有 notable 变更记录于此。按时间倒序排列。

## 2026-12-18 安全收口、rebase 合并与审计收底

- 安全收口（#60）：新增 `core/path_safety.py`（`confine_path` / `confine_prefix` / `confine_child_file`），文件与命令参数收口到工作目录、系统临时目录或 `RUNNER_TEMP`；`tools/validate_outputs.py` 改用固定子命令 / 选项允许列表；清掉 SonarCloud 17 条安全告警（路径注入、命令 / 参数注入、PATH 解析）。
- rebase 不再丢新源（#58）：`update.yml` 去掉全局 `-Xtheirs`，新增 `tools/merge_sources_on_rebase.py`，按条目 URL 身份把本轮自动禁用叠到上游版本上，保住 `discover-sources.yml` 并发追加的源；推送前复核合并结果并重跑 `validate_config`。`output/*`、`README.md` 冲突仍取 CI 版本。
- 审计收底（#61）：
  - `global.*` 纳入 cn-block 复测通过节点（复测结果替换首次失败记录，与首次通过节点共用同一套评分与 `top_n` 排序）；`verified` 仍只取首次全量通过。
  - 来源连续死亡计数按上轮 stats 跨轮继承，清理建议与 ≥2 次健康告警恢复生效；死亡计数只采用晚于上一份 stats 或审计报告的观测，`overall-timeout` 不计入。
  - TCP 预筛返回已验证 IP，探活 / 真测 / 复测在构建 sing-box 配置前把域名钉到该 IP（保留 TLS SNI 与 WS/httpupgrade/h2 Host），防 DNS 重绑定；无 TLS gRPC 无法钉 IP 时按 SSRF 拦截。发现工具共用 `core.tester.pin_node_to`。
  - 节点 tag 去重改用集合追踪并循环消歧，预占 `direct` / `proxy` / `♻️ Auto` / `🚀 Proxy` / `其他` 与地区组名，避免与已有 `#N` 后缀或客户端保留名冲突。
  - `all.*` 生成时给节点名补国旗前缀，前端 `extractRegion` 支持任意国旗 emoji；`docs/sources.html` 的 `classifySource` 要求 `ok && nodes > 0`。
  - 其他边界：`fetch_all` 总超时为未完成源补 `overall-timeout` 记录；显式 YAML `null` 的 `ignore_protocols` / `blocked.ports` 按空列表处理；`core/geo.py` 先按域名上限截断再分批解析；审计报告新增 `generated_at_utc`。

## 2026-12-17 每周自动发现新订阅源

- 新增 `discover-sources.yml`：每周日 20:00 UTC 搜一轮公开节点仓库，全部门槛通过才把新源直推默认分支，单次最多 3 个、活跃源封顶 120 个；手动运行默认 `dry_run`，只评估不写盘。
- 新增 `core/discovery.py` 与 `tools/discover_new_sources.py`：仓库信誉（非 fork、近 30 天有推送、`stars >= 3` 或建库满 30 天）、链接白名单（只收 `raw.githubusercontent.com` / `gist.githubusercontent.com` / `cdn.jsdelivr.net` 的 https 直链）、试抓解析（至少 15 个节点）、净新增（池外节点里至少 10 个解析确认为公网地址）、抽样真测（至少 3 个通过且通过率 >= 10%）五道门槛，逐条记录判定原因。
- 测前剔私网：指向私有/回环/云元数据地址的节点在计数前就被丢掉；池外节点先解析确认公网再把 `server` 钉到该 IP 送测（TLS `server_name`、WS 默认 Host 不变），避开 DNS 重绑定；确认不到 10 个公网新节点就不放行。
- 历史黑名单从 `config/sources.yaml` 的提交历史重建（走 GitHub Contents API，不依赖完整 clone），历史上被移除或停用过的 URL 不会被再次引入；超过回溯上限（默认 300 条提交）或读取出错时本轮直接放弃，不用不完整的黑名单入库。
- README 里指向别家仓库的直链，目标仓库也要过同一套信誉门槛，不能绕过星标与建库天数。
- 池子按行切片解析，不受 `parse_content()` 的 10MB 截断影响，避免把池子尾部已有节点误当净新增。
- 新增来源带 `discovered: YYYY-MM-DD` 标记，发现记录写入 `output/source_discovery_log.json`（保留最近 30 次）；写盘前必须通过 `tools/validate_config.py`，失败则整轮放弃，不弄脏默认分支。
- `core/fetcher.py` 新增 `fetch_text_validated()`：复用现有 SSRF 解析与逐跳重定向校验的单 URL 抓取入口。
- 追加新源现在能容忍 `sources:` 块里的注释：块内注释、`sources: # 注释`、`sources: []  # 注释` 都会先探测既有条目缩进再插入，追加后的配置仍是合法 YAML 且缩进一致（此前只加一行注释就会让周任务永久失败）。
- 历史版本内容改为严格解码：base64 与 UTF-8 都用严格模式，内容为空或解不开直接报错中止本轮，不再把坏字节静默当成"这个版本没记录"而让已移除的源重新入库；README 读不完整只跳过该仓库。
- 历史分页不再硬编码 10 页：页数由 `--history-commits` 推导，截断提示与实际拉取行为一致（此前调到 1000 以上也拉不到东西）。
- 主机归一化统一到 `_url_repo()`（尾点、大小写），`cdn.jsdelivr.net./gh/owner/repo@…` 这种能过白名单的直链不再按 `gh/owner` 做信誉检查。
- `discover-sources.yml` 在 rebase 之后、推送之前新增 `tools/check_active_sources.py` 复核活跃源数量未超过 120，超限则中止本轮（并发维护者的新增可能让结果越界）。
- 新增 110 条单测覆盖全部门槛与边界（假 transport / 假抓取 / 假测试器，不联网）。
- 追加新源时续行缩进只认映射键行：条目以 `- ignore_protocols:` 打头、嵌套列表缩进 4 空格时，新条目的 `name:` 不再被渲染成 4 空格（那样会让 YAML 非法，该配置永远加不进源）。
- 历史黑名单对坏 YAML fail-closed：某个历史版本的 `config/sources.yaml` 解析不了时带 commit SHA 报错中止本轮，不再靠逐行兜底静默漏掉 `- https://…` 这类字符串条目。
- 候选文件先过滤再占名额：路径带空格/百分号编码拼不出合法直链的文件、已配置的文件不再占用 `max_files_per_repo` 名额，也不会因为文件树非空就断掉 README 兜底。
- `--apply` 写入顺序改为配置 + 日志同批提交：日志写不进去时回滚 `config/sources.yaml`，不在本地留下没有发现记录的新增源（重跑会把它当已知跳过，日志永远补不上）。
- `tools/validate_config.py` 按归一化口径查重：`:443` 默认端口与主机大小写不再能把同一条 URL 换个写法绕过重复校验。
- 归一化键保留 IPv6 主机的方括号：`[2001:db8::1]:1234` 与 `[2001:db8::1:1234]` 是两个端点，不会因为去括号而被误判成重复源（查重口径两侧共用）。
- 「至少 15 个有效节点」按剔除私网/云元数据后的节点数算（与模块说明一致）：堆 5 个 `127.0.0.1` 不能再把只有 10 个公网节点的订阅送过门槛。
- 追加新源的续行缩进固定为「条目缩进 + 2」，不再从既有行推断：`- url: >-` 的块标量内容行与 `- ignore_protocols:` 下的嵌套列表都不再把新条目带偏。
- 历史分页区分三种情况：空数组才是「历史读完了」；非数组响应或缺 `sha` 的条目录错误且中止本轮，不再拿部分历史建黑名单。
- README 兜底链接也改为先过已配置/信誉门槛再占候选名额（扫描上限 10 条），前两条链接已配置时第三条合格链接不再被埋没。
- `--apply` 写入前重读配置：评估期间人工改过 `config/sources.yaml`（停用、删除、手加源）时拒绝写入并提示重跑，不用旧文本覆盖。
- 发现中止时也写本次运行的失败报告（`status: error` + 原因），退出码仍非零；artifact 里不再只有旧的长期日志。
- 发现日志的活跃源计数标注为发现时快照（`active_sources_counts_are_snapshot`）：rebase 合入上游并发新增后实际推送值可能更高。
- 追加新源改用 YAML 节点定位：顶层 `sources` 键按根映射找（`metadata` 下同名的 `sources` 不再被误写），插入点取最后一个条目的结构化结束位置（块标量里的 `#` 行是值，不再被当注释——此前会把新条目插进块标量中间，静默改掉旧条目的 `name`）。
- `_verify_appended` 除新增条目外还核对已有条目逐条未变，这类静默改动在写盘前就会被拦住。
- 本地 `--apply` 写入顺序改为「日志先落临时文件 → 写配置 → 替换日志」：日志写不进去时根本不改配置；替换失败要回滚时，先重读配置，只在它仍是本轮写出的版本时才回滚，否则保留人工保存的改动并提示核对。
- 可预期的运行失败也写本次失败报告：配置不是合法 UTF-8、`--singbox` 路径不可用时转成 `DiscoveryError`（外层再兜底 `OSError`/`UnicodeDecodeError`），不再只留一段 traceback。
- 查重键保留 userinfo：同主机同路径、不同凭据的两个源不再被误判为重复；含日期模板（`%`）的 URL 按原串比较，`%Y` 与 `%y` 抓取时展开成不同主机，不会被主机小写化合成一个键。
- 第八轮的失败报告测试改用本地错误（`--history-commits 0`）触发，不再依赖真实 GitHub 请求。

## 2026-12-17 百分号编码修复与死源清理

- `fetcher.Source.resolved_url` 只对 `kind: dynamic` 源展开日期模板（#57）：普通源的 `%20` / `%E4%B8%AD` 等百分号编码原样保留；dynamic 源先保护规范大写 `%XX` 再交给 `strftime`，日期指令与编码混用不再互相破坏。
- `tools/audit_sources.py` 按 URL 继承连续死亡计数，换 URL 不继承旧计数，空 `name` 不再串键（#53）。
- `tools/health_report.py` 排除已停用或已从 `config/sources.yaml` 删除的源，不再把旧源计入 `dead_2_plus`、清理建议与待停用告警（#53）。
- 删除 `config/sources.yaml` 里 20 个早已 `enabled: false` 的死源，87 个活跃源逐条未动（#53）。

## 2026-12-16 导出与校验大修

- `.json` 改为 sing-box 1.12+ 新格式（#52，CI 固定 v1.14.9 校验）：`urltest`、`interval: "600s"`、`dns.servers[{type:"https",...}]`、`dns.final`、`route.default_domain_resolver`，移除旧版无法加载的配置；跳过 sing-box 不支持的 SSR，selector / 分组只引用实际输出的 outbound。
- `.yaml`（mihomo）：`skip-cert-verify` 只在上游显式 insecure 时输出，YAML 对 `08`/`09` 等会被 go-yaml 误读的字符串强制加引号（#52）。
- `.urls`：IPv6 加方括号，凭据 / 路径 / 查询参数使用 RFC3986 编码（#52）。
- 解析与生成统一 schema 收窄（#52）：vmess 未知 cipher、非法 VLESS flow、SS 未知 method 或非法 2022 密钥、hysteria2 有 obfs 缺密码、REALITY 公钥 / short-id 非法、空 server / 非法端口等节点被过滤。
- 新增 `tools/validate_outputs.py` 客户端校验门禁（`sing-box check` + `run` 启动冒烟、`mihomo -t`、`.urls` 回读）（#52）；`update.yml` 发布前对 `verified` / `global` 强制校验，`all` 校验失败时保留上一版 `all.*` 并继续发布其余档位；CI 固定 sing-box v1.14.9、mihomo v1.19.35 并校验 SHA256。
- 前端导出重写为 `docs/exporter.js` ES module（#52）：修正 `ss`/`socks5` outbound 类型、TLS 与 transport 字段、UTF-8 安全 Base64、selector 只引用实际输出节点。
- 新增 `.github/workflows/ci.yml`（ruff、basedpyright、Python / 前端测试、真实 `all.yaml` 客户端校验）与前端导出测试（#52）。
- 抓取器新增 SSRF 与逐跳重定向校验；真测 0 通过时 `verified` / `global` 保留上一轮（不再用未经真测的 TCP 节点填充），`all.*` 仍保留全量池（#52）。
- README 的北京时间调度表断言放宽为「写了就必须和 cron 一致，不写也通过」（#56），用户精简时段说明后不再拦 CI。

## 2026-11-04 Clash REALITY 开启 ML-KEM

- 修复：Clash 输出的 VLESS REALITY 节点在 `reality-opts` 中加入 `support-x25519mlkem768: true`。Xray 26.9.8 起 REALITY 服务端要求 X25519MLKEM768，mihomo/FlClash 默认不发送会导致认证失败（FlClash #2877）。同时把 Clash 输出中 REALITY 节点的 `client-fingerprint` 统一为 `chrome`：mihomo 当前的 utls 只有 chrome 指纹带 ML-KEM，firefox/safari/ios/qq 和约一半的 random 即使开了开关也会失败（MetaCubeX/mihomo#3193）。代价是 chrome 指纹更易被 DPI 识别，且旧版 REALITY 服务端可能不接受 ML-KEM。非 REALITY 节点的指纹不变，sing-box 与 V2Ray 链接输出不变。
- 新增环境变量 `CLASH_REALITY_MLKEM`（默认开启）：设为 `0`/`false` 时恢复旧行为，不加 ML-KEM 开关、保留节点原指纹，供主要连旧版 REALITY 服务端的 fork 使用。
- 修复：普通 `vless+tls` 链接的 `fp` 参数以前被解析器丢弃，现在会保留，Clash 输出带上 `client-fingerprint`，sing-box 配置带上 `utls`。

## 2026-10-16 国内检查缓存、守门与 Pages 测速

- 修复：by_region 中文文件名在 rebase 冲突列表里被 git 转义成带引号的形式，自动解决冲突失效导致推送失败；提交步骤设置 `core.quotePath false`。
- 国内检查结果跨轮缓存（`china_cache.json`，放在 data 分支）：可达结果 12 小时、不可达 24 小时内直接复用，额度用来检查排名更靠后的节点。
- 国内检查完全失败（GlobalPing 故障或额度用完）时，verified 保留上一轮，不再把未经国内验证的海外结果发布成 verified。
- CI 缩水守门默认从 0（关闭）改为 0.5；连续保留上限 3 轮，避免真实缩水时一直发布旧节点。
- 明文 HTTP/SOCKS 代理（无 TLS）不再进入 verified/global。
- Pages：删除"网关连通性测速"。它实际请求的是 speed.cloudflare.com，测不到节点本身。改为显示 CI 实测结果（国内可达 / 海外可用和延迟），新增"只看 CI 实测通过""只看国内可达"筛选和按实测延迟排序。

## 2026-10-16 改写历史：移除 output/ 的历史版本

- 已从 `main` 的全部历史中删除 `output/` 目录（这些是每轮自动生成的产物），代码、文档、配置的历史完整保留，当前产物另作为一个提交恢复。仓库克隆体积从约 1.5 GB 降到约 20 MB。
- 所有提交 SHA 已变化。fork 或本地克隆请执行 `git fetch origin && git reset --hard origin/main`（会丢弃本地改动，请先备份），或者重新 fork。
- 改写前的 `main` 保留在 `refs/backup/main-pre-rewrite`（默认克隆不会拉取）。

## 2026-10-16 大文件迁到 data 分支

- `all.*`（约 30 MB）、`geo_cache.json`、`node_stability.json`、`score_details.json` 不再提交到 `main`，改为每轮以**单个孤立提交强推到 `data` 分支**。`main` 每轮新增从约 35 MB 降到约 1 MB，`data` 分支始终只有一个提交。
- CI 开跑前从 `data` 分支恢复 `geo_cache.json` / `node_stability.json`。迁移后的第一轮 `data` 分支还不存在，沿用 `main` 里的旧副本。
- **订阅地址变化**：`verified.*` / `global.*` 不变；`all.*` 改为 `.../AutoMergePublicNodes-Optimized@data/output/all.yaml`（raw 为 `.../data/output/all.yaml`）。Pages 网关已同步修改。
- `main` 已有的约 1.5 GB 历史不在本次处理范围（需要改写历史并强推）。

## 2026-10-16 国内检查、评分与测试器修复

### 🐛 产出修复
- `global.*` 改为基于全部海外真测通过节点构建。此前国内检查把不可达节点从 `valid` 中剔除后，`global.*` 也跟着丢失这些节点（上一轮 471 个真测通过，global 只剩 106 个）。
- 国内检查（GlobalPing）改为三态：可达 / 实测不可达 / 未知。额度用完、探针离线、超时都记为"未知"，不再当作不可达。
- 先查 `/v1/limits` 的剩余额度，按"剩余 - 预留 20"收缩预算，单轮最多检查 200 个（`--china-check-max`），按评分顺序优先检查。遇到 429 立即停止创建测量。匿名额度为每 IP 每小时 250 次；可选环境变量 `GLOBALPING_TOKEN`（同一账号的所有 token 共用 500 次/小时额度）。
- 国内检查从 TCP traceroute 改为 **TCP ping**（从国内探针向节点端口真实握手 3 次，任意一次成功即可达）。traceroute 在国际链路上末跳常为空：抽样 10 个节点，traceroute 判 0 个可达，TCP ping 判 4 个可达。
- 同一 `server:port` 只测一次。

### 📊 评分
- 抖动改为同一目标（YouTube 204）热连接采样的极差。此前用不同目标之间的延迟偏差，测到的是距离差，所有节点都 ≥ 323ms，超过 400ms 阈值，抖动因子（15 分）恒为 0。
- 统计：`nodes_real_ok` 改为海外真测通过数；新增 `nodes_china_reachable` / `nodes_china_unreachable` / `nodes_china_unknown`。

### ⚡ 测试器
- Netflix / ChatGPT 解锁检测挪到 `success` 置位之后，并单独限时 4s；单节点总超时触发时，已通过的结果会保留。此前解锁检测较慢时，会把已通过的节点判成 `test_one_timeout`。
- Netflix 只认 200（此前 403 也算解锁）；ChatGPT 解析 `cdn-cgi/trace` 的 `loc=`，排除不支持的地区（此前任何地区都返回 200）。
- sing-box 报 `address already in use`（端口竞态）时换端口重试一次。

### 🎯 采样
- 新增 15% 来源探索配额：每个来源轮流取 TCP 最快的节点，无历史数据的来源优先，打破"历史分低 → 不被测 → 分数一直低"的反馈环。

### 🕒 调度
- cron 从 `0 */6` 改为 `23 */6`，避开整点高峰（整点调度实测常被延迟 3~4 小时）。
- `push` 触发限定为 `main` 分支，`Commit & push` 步骤只在默认分支执行。此前推送任何功能分支都会触发流水线，并把未合并的分支提交 rebase 后推上 main。

## 2026-06-22 动态订阅网关与防投毒

### 🌐 动态订阅网关（GitHub Pages）
- 新增 `docs/index.html`：浏览器端实时筛选全量节点池，按地区/协议/关键词过滤，本地生成 Clash YAML / Base64 / sing-box JSON 订阅。
- 多 CDN 故障转移（jsDelivr → Statically → GitHub Raw），单源挂掉仍可用；浏览器端 TCP 测速，标红超时节点。
- 新增 `docs/sources.html`：订阅源健康面板，含 30 轮运行漏斗、死源清单、源贡献排行。
- 部署方式：GitHub Pages 从 `main` 分支 `/docs` 目录自动构建（Pages 服务端监听，非 workflow 部署步骤）。CI 推送 `output/` 后页面自动刷新。

### 🔒 SSRF 防投毒
- 在 `core/filtering.py` 增加私有地址 / 云元数据端点拦截：剔除 `server` 指向 RFC1918、本地环回、`169.254.169.254` 等的恶意节点，保护 CI 环境。
- 新增 `tools/import_contract.py`：CI 阶段检查导入契约，防止悬空 import（曾因引入未实现模块导致 CI 连续崩溃）。

### 🧹 回退与清理
- 回退此前一次"工业级重构"：该重构引入大量 `_*` 占位模块（bloom_filter / concurrency_pool / singbox_api_tester 等），在单机 CI 下无法运行，导致连续失败。已回退到两步测活稳定版本，并清理残留僵尸文件（-4.1MB，12 文件）。
- 修正 stability ranking bonus 使用的 counter 字段。

## 2026-06-18 全量扩源与两阶段测活

- 新增 Telegram 频道源支持与频道发现工具 `tools/discover_tg_channels.py`。
- 全量扩源：新增 43 个 Telegram 频道源，总源数从 64 提升至 107。
- 两阶段测活：100 并发轻量探活（只测 generate_204）先筛不可达节点，再对剩余做 50 并发完整真测，总耗时从 60+ 分钟降到约 8 分钟。
- 移除真测进程池门控，改用 `asyncio.Semaphore` 并发控制，解决高并发端口冲突。

## 2026-06-15 多维评分

- 7 因子加权评分：延迟、抖动、TCP、下载速度、指纹抗检测、协议历史、来源历史。
- REALITY / uTLS 优先，443 端口加成，跨周期稳定节点加分（`core/_fingerprint_test.py`）。

## 2026-06-14 (2.4.0) 分块输出与稳定性追踪

- 分块订阅输出（`chunks/`，每 100 节点一块）、按协议分文件（`by_protocol/`）、按地区分文件（`by_region/`）。
- 节点跨轮稳定性追踪（`node_stability.json`，连续通过/失败计数）。
- 降级容错、CI 失败自动开 Issue、源发现工具。

## 2026-06-12 (2.3.0) 可配置评分与可观测报告

- 可配置评分模板（`config/scoring.*.yaml`）、评分分项拆解。
- 健康报告、每日摘要、Actions Summary、README 状态区自动化（`core/readme_updater.py`）。

## 2026-05-01 (1.0.0) 初始版本

- 基于 sing-box 的真实代理测试流水线：聚合公开订阅源 → 去重 → TCP 预筛 → sing-box 真测 → 评分排序 → 输出多格式订阅。
