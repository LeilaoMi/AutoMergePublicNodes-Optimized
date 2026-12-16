"""PR #52 第三轮 CodeRabbit 意见回归测试（先红后绿）。"""
from __future__ import annotations

import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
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
        (work / "config").mkdir()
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


class CR34ReadmeScheduleTests(unittest.TestCase):
    def test_readme_beijing_schedule_matches_utc_cron(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("北京时间 02:23、08:23、14:23、20:23", readme)
        self.assertNotIn("北京时间 01:23、07:23、13:23、19:23", readme)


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
