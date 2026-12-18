# 客户端导入指南

本项目输出分四类：

| 输出 | 适合人群 | 说明 |
|---|---|---|
| `output/verified.*` | 中国大陆用户 | 海外 sing-box 真测通过，且国内探针能与节点端口完成 TCP 握手，数量通常少于 global |
| `output/global.*` | 海外用户，或 verified 不够用 | 海外真测通过（含跳过百度复测通过的节点），默认最多 300 个，不保证国内能连上 |
| `all.*`（`data` 分支） | 自己再测速 | 全量候选池，只去重，未经测试 |
| `output/local_verified.*` | 本地用户 | 需在本机手动运行 `tools/local_filter.py` 生成（CI 不自动产出），更贴近你的网络环境 |

> 建议普通用户优先导入 `verified.yaml` 或 `verified.txt`；如果数量太少，再尝试 `global.*`。

---

## Clash / Mihomo / Clash Verge Rev

`.yaml` 是 mihomo（Clash Meta）格式，带完整 DNS、分流规则与按地区分组；REALITY 节点默认开启 X25519MLKEM768 并统一用 chrome 指纹（主要连旧版 REALITY 服务端时可设环境变量 `CLASH_REALITY_MLKEM=0` 后本地重新生成）。

推荐文件：

```text
https://raw.githubusercontent.com/LeilaoMi/AutoMergePublicNodes-Optimized/main/output/verified.yaml
```

备用：

```text
https://raw.githubusercontent.com/LeilaoMi/AutoMergePublicNodes-Optimized/main/output/global.yaml
```

使用建议：

1. 新建订阅配置。
2. 粘贴 `verified.yaml` 链接。
3. 更新订阅。
4. 先使用内置 `♻️ Auto` 分组或按地区分组测速。
5. 如果节点少或不可用，切换到 `global.yaml`。

---

## v2rayN / v2rayNG

推荐文件：

```text
https://raw.githubusercontent.com/LeilaoMi/AutoMergePublicNodes-Optimized/main/output/verified.txt
```

备用：

```text
https://raw.githubusercontent.com/LeilaoMi/AutoMergePublicNodes-Optimized/main/output/global.txt
```

说明：

- `.txt` 是 base64 订阅，适合 v2rayN / v2rayNG 等通用订阅客户端。
- 如果客户端支持 URL 列表，也可以导入 `.urls`。

---

## Karing / sing-box

推荐文件：

```text
https://raw.githubusercontent.com/LeilaoMi/AutoMergePublicNodes-Optimized/main/output/verified.json
```

备用：

```text
https://raw.githubusercontent.com/LeilaoMi/AutoMergePublicNodes-Optimized/main/output/global.json
```

说明：

- `.json` 是 sing-box 1.12+ 配置结构，已带 selector / urltest / DNS / route（低于 1.12 的内核无法导入；CI 用 v1.14.9 校验）。
- Karing 如果导入失败，可以改用 `.txt` 或 `.yaml` 后通过订阅转换。

---

## Shadowrocket / Quantumult X / Loon / Surge

优先使用转换链接：

```text
output/verified.converter.md
output/global.converter.md
```

注意：

- 第三方订阅转换服务可能不可用，也可能记录你的订阅 URL。
- 更稳妥的方式是本地搭建 subconverter。
- 如果只想快速使用，可先从 `verified.converter.md` 选择对应客户端目标格式。

---

## 本地二次筛选

GitHub Actions 的测试环境一般在海外机房，不等于你的本地网络可用。可以运行：

```bash
python tools/local_filter.py --input output/global.urls --output-prefix local_verified --top-n 100
```

生成：

```text
output/local_verified.txt
output/local_verified.urls
output/local_verified.yaml
output/local_verified.json
```

如果只想生成轻量输出：

```bash
python tools/local_filter.py --input output/all.txt --output-mode light --top-n 200
```

---

## 常见问题

### verified 数量很少，是不是项目坏了？

通常不是。公共节点波动大，而 verified 要同时满足两条：海外 sing-box 真测通过，并且国内探针能连上节点端口。国内检查受 GlobalPing 免费额度限制，每轮最多新检查 200 个，结果会跨轮缓存，几轮后覆盖面会变大。数量不够时用 `global.*`。

### 导入 Clash 后所有节点都不能用？

建议按顺序检查：

1. 更新订阅是否成功。
2. 系统时间是否正确。
3. 客户端内核是否支持 VLESS / Reality / Hysteria2 / TUIC / AnyTLS；导入 `.json` 需要 sing-box 1.12 或更新的内核。
4. 尝试 `global.yaml`。
5. 运行 `tools/local_filter.py` 做本地筛选。

### 为什么 all.* 数量多但很多不可用？

`all.*` 是候选池，主要给用户或第三方工具再测速，不代表真实可用。