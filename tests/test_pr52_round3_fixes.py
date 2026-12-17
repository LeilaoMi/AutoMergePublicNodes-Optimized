"""PR #52 第三轮 CodeRabbit 意见回归测试（先红后绿）。"""
from __future__ import annotations

import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections.abc import Iterable
from pathlib import Path
from typing import Any

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.generator import node_to_url, regenerate_output_from_yaml, write_outputs
from core.parser import Node, parse_clash_proxy, parse_content

ROOT = Path(__file__).resolve().parents[1]
UUID = "11111111-1111-1111-1111-111111111111"


def _find_bin(env_name: str, name: str) -> str | None:
    explicit = os.environ.get(env_name)
    candidates = [explicit] if explicit else []
    candidates += [str(ROOT / name), str(ROOT / f"bin/{name}"), shutil.which(name)]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return str(candidate)
    return None


class CR31ServerNameCaseTests(unittest.TestCase):
    def test_compare_node_fields_ignores_server_name_case(self) -> None:
        from tools.validate_outputs import _compare_node_fields

        expected = Node("http", "h-upper", "Proxy.Example.COM", 443, {
            "tls": {"enabled": True, "server_name": "Proxy.Example.COM", "insecure": False},
        })
        actual = copy.deepcopy(expected)
        actual.server = "proxy.example.com"
        actual.raw["tls"] = {"enabled": True, "server_name": "proxy.example.com", "insecure": False}
        self.assertEqual(_compare_node_fields(expected, actual), [])

        different = copy.deepcopy(expected)
        different.raw["tls"] = {"enabled": True, "server_name": "other.example.com", "insecure": False}
        self.assertTrue(_compare_node_fields(expected, different))

    def test_clash_http_tls_uppercase_host_roundtrip_through_https_uri(self) -> None:
        from tools.validate_outputs import _compare_node_fields

        node = parse_clash_proxy({
            "name": "h-upper",
            "type": "http",
            "server": "Proxy.Example.COM",
            "port": 443,
            "tls": True,
        })
        assert node is not None
        url = node_to_url(node)
        self.assertTrue(url.startswith("https://Proxy.Example.COM:443"), url)
        parsed = parse_content(url)
        self.assertEqual(len(parsed), 1)
        self.assertEqual(_compare_node_fields(node, parsed[0]), [])


class CR32WorkflowPreserveAllTests(unittest.TestCase):
    OLD_ALL = {
        "all.yaml": "old all.yaml\n",
        "all.txt": "old all.txt\n",
        "all.json": "old all.json\n",
        "all.urls": "old all.urls\n",
        "all.converter.md": "old all.converter.md\n",
    }

    def _run_commit_push(self, all_valid: bool) -> tuple[Path, Path, Path]:
        workflow = yaml.safe_load((ROOT / ".github/workflows/update.yml").read_text(encoding="utf-8"))
        step = next(s for s in workflow["jobs"]["update"]["steps"] if s.get("name") == "Commit & push")
        script = str(step["run"])

        root = Path(tempfile.mkdtemp(prefix="pr52-wf-"))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        origin = root / "origin.git"
        work = root / "work"
        seed = root / "seed"
        runner_temp = root / "runner-temp"
        runner_temp.mkdir()

        git_env = dict(os.environ)
        git_env.update({
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_SYSTEM": os.devnull,
            "GIT_AUTHOR_NAME": "Test",
            "GIT_AUTHOR_EMAIL": "test@example.com",
            "GIT_COMMITTER_NAME": "Test",
            "GIT_COMMITTER_EMAIL": "test@example.com",
        })

        def git(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
            return subprocess.run(["git", *args], cwd=cwd, env=git_env, check=True,
                                  capture_output=True, text=True)

        git(root, "init", "--bare", "-q", str(origin))
        git(root, "init", "-q", "-b", "main", str(work))
        (work / ".gitignore").write_text((ROOT / ".gitignore").read_text(encoding="utf-8"), encoding="utf-8")
        (work / "README.md").write_text("# test\n", encoding="utf-8")
        # Commit & push 现在会调 tools/ 里的配置合并与校验（config/sources.yaml 的并发保护），
        # 这些脚本随 checkout 一起在 work 里，fixture 也要带上
        shutil.copytree(ROOT / "tools", work / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(ROOT / "core", work / "core", ignore=shutil.ignore_patterns("__pycache__"))
        (work / "config").mkdir()
        for extra in sorted((ROOT / "config").glob("*.yaml")):
            if extra.name != "sources.yaml":
                shutil.copy(extra, work / "config" / extra.name)
        (work / "config/sources.yaml").write_text("sources: []\n", encoding="utf-8")
        (work / "output").mkdir()
        (work / "output/verified.txt").write_text("old-verified\n", encoding="utf-8")
        git(work, "add", ".")
        git(work, "commit", "-q", "-m", "initial main")
        git(work, "remote", "add", "origin", str(origin))
        git(work, "push", "-q", "-u", "origin", "main")

        git(root, "init", "-q", "-b", "data", str(seed))
        for name, content in self.OLD_ALL.items():
            path = seed / "output" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        (seed / "output/geo_cache.json").write_text('{"round":"old"}\n', encoding="utf-8")
        git(seed, "add", "-f", "output")
        git(seed, "commit", "-q", "-m", "data: old")
        git(seed, "remote", "add", "origin", str(origin))
        git(seed, "push", "-q", "origin", "data:refs/heads/data")

        # 本轮运行产出的文件（all.* 为未通过校验的新内容）
        (work / "output/all.yaml").write_text("new invalid all.yaml\n", encoding="utf-8")
        (work / "output/all.txt").write_text("new invalid all.txt\n", encoding="utf-8")
        (work / "output/all.json").write_text("new invalid all.json\n", encoding="utf-8")
        (work / "output/all.urls").write_text("new invalid all.urls\n", encoding="utf-8")
        (work / "output/all.converter.md").write_text("new invalid all.converter.md\n", encoding="utf-8")
        (work / "output/geo_cache.json").write_text('{"round":"new"}\n', encoding="utf-8")
        (work / "output/verified.txt").write_text("new-verified\n", encoding="utf-8")
        (work / "README.md").write_text("# updated\n", encoding="utf-8")
        if all_valid:
            (runner_temp / "all-valid").write_text("", encoding="utf-8")

        env = dict(git_env)
        env.update({"DEFAULT_BRANCH": "main", "RUNNER_TEMP": str(runner_temp)})
        proc = subprocess.run(["bash", "-e", "-c", script], cwd=work, env=env,
                              capture_output=True, text=True, timeout=90)
        self.assertEqual(proc.returncode, 0, proc.stdout + "\n" + proc.stderr)
        return origin, work, runner_temp

    def _show(self, origin: Path, spec: str) -> str:
        proc = subprocess.run(["git", "--git-dir", str(origin), "show", spec],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout

    def test_all_validation_failure_keeps_previously_published_all_files(self) -> None:
        origin, _work, _rt = self._run_commit_push(all_valid=False)
        for name, content in self.OLD_ALL.items():
            self.assertEqual(self._show(origin, f"refs/heads/data:output/{name}"), content, name)
        self.assertEqual(self._show(origin, "refs/heads/data:output/geo_cache.json"), '{"round":"new"}\n')
        # main 不应出现 all.*
        missing = subprocess.run(
            ["git", "--git-dir", str(origin), "show", "refs/heads/main:output/all.yaml"],
            capture_output=True, text=True,
        )
        self.assertNotEqual(missing.returncode, 0)

    def test_all_validation_success_publishes_new_all_files(self) -> None:
        origin, _work, _rt = self._run_commit_push(all_valid=True)
        self.assertEqual(self._show(origin, "refs/heads/data:output/all.yaml"), "new invalid all.yaml\n")
        self.assertEqual(self._show(origin, "refs/heads/data:output/all.txt"), "new invalid all.txt\n")
        self.assertEqual(self._show(origin, "refs/heads/data:output/all.json"), "new invalid all.json\n")
        self.assertEqual(self._show(origin, "refs/heads/data:output/all.urls"), "new invalid all.urls\n")
        self.assertEqual(self._show(origin, "refs/heads/data:output/all.converter.md"),
                         "new invalid all.converter.md\n")


class CR33AndA1MetadataMatchingTests(unittest.TestCase):
    def test_regenerate_does_not_copy_insecure_across_transports(self) -> None:
        yaml_text = f"""proxies:
  - name: A-http
    type: vless
    server: same.example.com
    port: 443
    uuid: {UUID}
    tls: true
    servername: same.example.com
    network: http
    http-opts:
      method: GET
      path:
        - /x
      host:
        - a.example.com
  - name: B-tcp
    type: vless
    server: same.example.com
    port: 443
    uuid: {UUID}
    tls: true
    servername: same.example.com
    skip-cert-verify: true
"""
        urls = (
            f"vless://{UUID}@same.example.com:443?security=tls&sni=same.example.com"
            "&allowInsecure=1&type=tcp#B-tcp\n"
        )
        with tempfile.TemporaryDirectory() as d:
            yaml_path = Path(d) / "verified.yaml"
            yaml_path.write_text(yaml_text, encoding="utf-8")
            (Path(d) / "verified.urls").write_text(urls, encoding="utf-8")
            regenerate_output_from_yaml(str(yaml_path), d, "verified", repo_path="o/r")
            doc = yaml.safe_load((Path(d) / "verified.yaml").read_text(encoding="utf-8"))
            # 两个节点同 server，按协议/传输区分：只有 B-tcp 保留 insecure
            by_transport = {}
            for p in doc["proxies"]:
                if p.get("server") != "same.example.com":
                    continue
                key = p.get("network", "tcp")
                by_transport[key] = p
            self.assertEqual(set(by_transport), {"http", "tcp"})
            self.assertNotIn("skip-cert-verify", by_transport["http"])
            self.assertTrue(by_transport["tcp"].get("skip-cert-verify"))

    def test_regenerate_same_tag_nodes_do_not_borrow_other_insecure(self) -> None:
        yaml_text = f"""proxies:
  - name: dup
    type: vless
    server: a.example.com
    port: 443
    uuid: {UUID}
    tls: true
    servername: a.example.com
    skip-cert-verify: true
  - name: dup
    type: vless
    server: b.example.com
    port: 443
    uuid: {UUID}
    tls: true
    servername: b.example.com
"""
        urls = (
            f"vless://{UUID}@a.example.com:443?security=tls&sni=a.example.com&allowInsecure=1#dup\n"
            f"vless://{UUID}@b.example.com:443?security=tls&sni=b.example.com#dup\n"
        )
        with tempfile.TemporaryDirectory() as d:
            yaml_path = Path(d) / "verified.yaml"
            yaml_path.write_text(yaml_text, encoding="utf-8")
            (Path(d) / "verified.urls").write_text(urls, encoding="utf-8")
            regenerate_output_from_yaml(str(yaml_path), d, "verified", repo_path="o/r")
            doc = yaml.safe_load((Path(d) / "verified.yaml").read_text(encoding="utf-8"))
            by_server = {p["server"]: p for p in doc["proxies"] if p.get("server") in ("a.example.com", "b.example.com")}
            self.assertTrue(by_server["a.example.com"].get("skip-cert-verify"))
            self.assertNotIn("skip-cert-verify", by_server["b.example.com"])



BEIJING_OFFSET_MINUTES = 8 * 60

# README 里「北京时间 02:23、08:23、14:23、20:23」这种列表：标记后面紧跟至少两个 HH:MM。
# 只认列表（两个以上），单个时间往往只是「更新时间」，不该被当成调度表来校验。
_BEIJING_SCHEDULE_RE = re.compile(
    r"北京时间\s*[：:]?\s*(\d{1,2}[:：]\d{2}(?:\s*[、，,/／]\s*\d{1,2}[:：]\d{2})+)"
)
_BEIJING_TIME_RE = re.compile(r"(\d{1,2})[:：](\d{2})")


def _expand_cron_field(field: str, low: int, high: int) -> set[int]:
    """把单个 cron 字段（`*`、`*/6`、`0,6,12,18`、`1-5/2`、`5`）展开成取值集合。"""
    values: set[int] = set()
    for chunk in field.split(","):
        chunk = chunk.strip()
        if not chunk:
            raise ValueError(f"cron 字段里有空项: {field!r}")
        step = 1
        if "/" in chunk:
            chunk, step_text = chunk.split("/", 1)
            step = int(step_text)
            if step <= 0:
                raise ValueError(f"cron 步长必须为正: {field!r}")
        if chunk == "*":
            start, end = low, high
        elif "-" in chunk:
            start_text, end_text = chunk.split("-", 1)
            start, end = int(start_text), int(end_text)
        else:
            start = int(chunk)
            end = high if step > 1 else start
        if not (low <= start <= end <= high):
            raise ValueError(f"cron 字段越界: {field!r}")
        values.update(range(start, end + 1, step))
    return values


def _cron_beijing_times(expr: str) -> set[str]:
    """一个 UTC cron 表达式换算成北京时间（UTC+8）的 `HH:MM` 集合，跨日会绕回。"""
    fields = expr.split()
    if len(fields) < 5:
        raise ValueError(f"cron 需要 5 个字段: {expr!r}")
    minutes = _expand_cron_field(fields[0], 0, 59)
    hours = _expand_cron_field(fields[1], 0, 23)
    times: set[str] = set()
    for hour in hours:
        for minute in minutes:
            local = (hour * 60 + minute + BEIJING_OFFSET_MINUTES) % (24 * 60)
            times.add(f"{local // 60:02d}:{local % 60:02d}")
    return times


def _workflow_crons(workflow_text: str) -> list[str]:
    """从 workflow 原文里取出 `schedule:` 下的所有 `- cron:` 表达式。"""
    return [
        match.group(1).strip()
        for match in re.finditer(r"^\s*-\s*cron:\s*['\"]?([^'\"#\n]+)['\"]?", workflow_text, re.MULTILINE)
    ]


def _beijing_schedule_lists(readme_text: str) -> list[list[str]]:
    """README 里出现的每处北京时间调度列表，按出现顺序返回（已归一化成 `HH:MM`）。"""
    lists: list[list[str]] = []
    for match in _BEIJING_SCHEDULE_RE.finditer(readme_text):
        times = [f"{int(hour):02d}:{minute}" for hour, minute in _BEIJING_TIME_RE.findall(match.group(1))]
        lists.append(times)
    return lists


def _readme_schedule_problems(readme_text: str, crons: Iterable[str]) -> list[str]:
    """README 与 cron 不一致的问题清单；README 不写调度列表时返回空列表（不拦精简）。"""
    expected = set().union(*(_cron_beijing_times(expr) for expr in crons))
    problems: list[str] = []
    for times in _beijing_schedule_lists(readme_text):
        listed = set(times)
        if len(listed) != len(times):
            problems.append(f"北京时间列表里有重复时间: {'、'.join(times)}")
        if listed != expected:
            stale = sorted(listed - expected)
            missing = sorted(expected - listed)
            problems.append(
                "README 的北京时间列表与 update.yml 的 cron 对不上:"
                f" 多出 {stale or '无'}、缺少 {missing or '无'}"
                f"（应恰好是 {'、'.join(sorted(expected))}）"
            )
    return problems


class CR34ReadmeScheduleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.crons = _workflow_crons((ROOT / ".github/workflows/update.yml").read_text(encoding="utf-8"))

    def test_update_workflow_has_parseable_cron(self) -> None:
        self.assertTrue(self.crons, "update.yml 里没找到 - cron: 调度")
        self.assertEqual(_cron_beijing_times(self.crons[0]), {"02:23", "08:23", "14:23", "20:23"})

    def test_readme_beijing_schedule_matches_utc_cron(self) -> None:
        """README 写了北京时间调度表就必须和 cron 换算一致；用户精简删掉整段也不算错。"""
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(_readme_schedule_problems(readme, self.crons), [])

    def test_slimmed_readme_without_schedule_list_passes(self) -> None:
        """9ed9383 之后 README 只剩「每 6 小时一次」，没有北京时间列表，测试应直接通过。"""
        readme = (
            "## 自动运行\n\n"
            "- **时间**：cron 配置为每 6 小时一次，但 GitHub Actions 的定时调度存在平台延迟，"
            "实测中位间隔约 13 小时，通常每天更新 1 到 2 次。\n\n"
            "| 指标 | 数值 |\n| --- | --- |\n| 更新时间 | 2026-12-17 01:51 |\n"
        )
        self.assertEqual(_beijing_schedule_lists(readme), [])
        self.assertEqual(_readme_schedule_problems(readme, self.crons), [])

    def test_correct_schedule_list_still_passes(self) -> None:
        readme = "- **时间**：cron 配置为每 6 小时一次（北京时间 02:23、08:23、14:23、20:23），但…\n"
        self.assertEqual(_readme_schedule_problems(readme, self.crons), [])

    def test_wrong_schedule_list_still_fails(self) -> None:
        """写错（比如 03:23 那组）必须报错，放宽不能变成不校验。"""
        readme = "- **时间**：cron 配置为每 6 小时一次（北京时间 03:23、09:23、15:23、21:23），但…\n"
        problems = _readme_schedule_problems(readme, self.crons)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("03:23", problems[0])

    def test_old_utc_23_schedule_is_reported(self) -> None:
        """cron 从 `23 23 */6` 改成 `23 */6` 后残留的旧时间也要被抓住。"""
        readme = "- **时间**：cron 配置为每 6 小时一次（北京时间 01:23、07:23、13:23、19:23）。\n"
        problems = _readme_schedule_problems(readme, self.crons)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("01:23", problems[0])

    def test_schedule_list_follows_cron_change(self) -> None:
        """校验是换算出来的，不是写死 02:23 那组：cron 改成 8 小时一次时列表也要跟着变。"""
        readme = "（北京时间 02:23、08:23、14:23、20:23）\n"
        self.assertTrue(_readme_schedule_problems(readme, ["23 2,10,18 * * *"]))
        readme = "（北京时间 04:23、12:23、20:23）\n"
        self.assertEqual(_readme_schedule_problems(readme, ["23 4,12,20 * * *"]), [])

    def test_cron_field_expansion(self) -> None:
        self.assertEqual(_cron_beijing_times("0 */8 * * *"), {"08:00", "16:00", "00:00"})
        self.assertEqual(_cron_beijing_times("30 0,6,12,18 * * *"), {"08:30", "14:30", "20:30", "02:30"})
        self.assertEqual(_cron_beijing_times("15 1-5/2 * * *"), {"09:15", "11:15", "13:15"})
        # UTC 18:23 跨日到北京时间次日 02:23
        self.assertIn("02:23", _cron_beijing_times("23 18 * * *"))


class CR35TrendAlertsTests(unittest.TestCase):
    def test_sync_latest_trend_run_recomputes_alerts(self) -> None:
        from core.stats import build_trend_alerts
        from tools.regenerate_preserved_outputs import _sync_latest_trend_run

        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            trend: dict[str, Any] = {
                "keep": 30,
                "runs": [
                    {"timestamp": "2026-12-16T01:00:00Z", "nodes_verified_output": 3, "nodes_real_ok": 10},
                    {"timestamp": "2026-12-16T07:00:00Z", "nodes_verified_output": 3, "nodes_real_ok": 10},
                ],
                "alerts": [],
            }
            (out / "trend_history.json").write_text(json.dumps(trend), encoding="utf-8")
            stats: dict[str, object] = {"timestamp": "2026-12-16T07:00:00Z", "nodes_verified_output": 1}
            _sync_latest_trend_run(out, stats, {"verified": 1})
            saved = json.loads((out / "trend_history.json").read_text(encoding="utf-8"))
            self.assertEqual(saved["runs"][-1]["nodes_verified_output"], 1)
            self.assertEqual(saved["alerts"], build_trend_alerts(saved["runs"]))
            self.assertIn("verified_drop_50pct", [a["type"] for a in saved["alerts"]])

    def test_regenerate_preserved_recomputes_alerts(self) -> None:
        from tools.regenerate_preserved_outputs import regenerate_preserved

        yaml_text = (
            "proxies:\n"
            "  - name: only\n"
            "    type: vless\n"
            "    server: only.example.com\n"
            "    port: 443\n"
            f"    uuid: {UUID}\n"
            "    tls: true\n"
            "    servername: only.example.com\n"
        )
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "output"
            out.mkdir()
            (out / "verified.yaml").write_text(yaml_text, encoding="utf-8")
            stats: dict[str, Any] = {
                "timestamp": "2026-12-16T07:00:00Z",
                "sources_healthy": 1,
                "sources_total": 1,
                "nodes_verified_output": 3,
                "nodes_global_output": 0,
                "output_guard": {
                    "verified": {"preserved": True, "preserved_streak": 1,
                                 "previous_count": 3, "proposed_count": 1},
                },
            }
            (out / "stats.json").write_text(json.dumps(stats), encoding="utf-8")
            (Path(d) / "README.md").write_text("# test\n", encoding="utf-8")
            trend = {
                "keep": 30,
                "runs": [
                    {"timestamp": "2026-12-16T01:00:00Z", "nodes_verified_output": 3,
                     "nodes_real_ok": 10},
                    {"timestamp": "2026-12-16T07:00:00Z", "nodes_verified_output": 3,
                     "nodes_real_ok": 10},
                ],
                "alerts": [],
            }
            (out / "trend_history.json").write_text(json.dumps(trend), encoding="utf-8")
            self.assertEqual(regenerate_preserved(str(out), repo_path="o/r"), {"verified": 1})
            saved = json.loads((out / "trend_history.json").read_text(encoding="utf-8"))
            self.assertIn("verified_drop_50pct", [a["type"] for a in saved["alerts"]])


class A2ZeroNodeFailClosedTests(unittest.TestCase):
    def test_write_outputs_empty_has_no_direct_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(write_outputs([], d, prefix="verified", repo_path="o/r"), 0)
            cfg = json.loads((Path(d) / "verified.json").read_text(encoding="utf-8"))
            selector = next(o for o in cfg["outbounds"] if o.get("type") == "selector")
            auto = next(o for o in cfg["outbounds"] if o.get("type") == "urltest")
            self.assertNotIn("direct", selector["outbounds"])
            self.assertNotEqual(selector.get("default"), "direct")
            self.assertEqual(auto["outbounds"], [])
            doc = yaml.safe_load((Path(d) / "verified.yaml").read_text(encoding="utf-8"))
            self.assertEqual(doc["proxies"], [])
            auto_group = next(g for g in doc["proxy-groups"] if g["name"] == "♻️ Auto")
            self.assertNotIn("DIRECT", auto_group.get("proxies", []))
            self.assertFalse(any("skip-cert-verify" in p for p in doc["proxies"]))

    def test_zero_node_outputs_rejected_by_real_clients(self) -> None:
        sb = _find_bin("SINGBOX_BIN", "sing-box")
        mh = _find_bin("MIHOMO_BIN", "mihomo")
        if not sb or not mh:
            self.skipTest("sing-box/mihomo binary not found")
        with tempfile.TemporaryDirectory() as d:
            write_outputs([], d, prefix="verified", repo_path="o/r")
            cfg = subprocess.run([sb, "check", "-c", str(Path(d) / "verified.json")],
                                 capture_output=True, text=True)
            self.assertNotEqual(cfg.returncode, 0, "sing-box must reject zero-node config")
            home = Path(d) / "mihomo-home"
            home.mkdir()
            check = subprocess.run([mh, "-t", "-f", str(Path(d) / "verified.yaml"), "-d", str(home)],
                                   capture_output=True, text=True)
            self.assertNotEqual(check.returncode, 0, "mihomo must reject zero-node config")


class A3GeneratorMarkerTests(unittest.TestCase):
    def test_clash_yaml_marks_explicit_insecure_semantics(self) -> None:
        secure = Node("vless", "secure", "secure.example.com", 443, {
            "uuid": UUID,
            "tls": {"enabled": True, "server_name": "secure.example.com", "insecure": False},
        })
        insecure = Node("vless", "insecure", "insecure.example.com", 443, {
            "uuid": UUID,
            "tls": {"enabled": True, "server_name": "insecure.example.com", "insecure": True},
        })
        with tempfile.TemporaryDirectory() as d:
            write_outputs([secure, insecure], d, prefix="verified", repo_path="o/r")
            doc = yaml.safe_load((Path(d) / "verified.yaml").read_text(encoding="utf-8"))
            self.assertIs(doc.get("x-insecure-explicit"), True)
            by_name = {p["name"]: p for p in doc["proxies"]}
            self.assertNotIn("skip-cert-verify", by_name["secure"])
            self.assertIs(by_name["insecure"].get("skip-cert-verify"), True)


if __name__ == "__main__":
    unittest.main()
