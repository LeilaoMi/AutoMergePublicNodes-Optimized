"""PR #52 第四轮 CodeRabbit 意见回归测试（先红后绿）。"""
from __future__ import annotations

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

from core.generator import node_to_url, regenerate_output_from_yaml
from core.parser import parse_clash_proxy

ROOT = Path(__file__).resolve().parents[1]
UUID = "11111111-1111-1111-1111-111111111111"


def _h2_clash_proxy(protocol: str) -> dict[str, Any]:
    """省略 h2-opts.host 的 Clash 节点：Clash 解析得到 host=[]。"""
    proxy: dict[str, Any] = {
        "name": f"{protocol}-h2",
        "type": protocol,
        "server": "H2.Example.COM",
        "port": 443,
        "tls": True,
        "servername": "h2.example.com",
        "skip-cert-verify": True,
        "network": "h2",
        "h2-opts": {"path": ["/grpc"]},
    }
    if protocol == "vmess":
        proxy["uuid"] = UUID
        proxy["cipher"] = "auto"
    elif protocol == "vless":
        proxy["uuid"] = UUID
    else:
        proxy["password"] = "trojan-pass"
    return proxy


class RegenerateCase(unittest.TestCase):
    """在临时 output 目录里跑一次保留产物重建，保留目录供断言。"""

    def regenerate(self, prefix: str, doc: dict[str, Any], urls: str) -> Path:
        work = Path(tempfile.mkdtemp(prefix="pr52-r4-"))
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        (work / f"{prefix}.yaml").write_text(
            yaml.dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")
        (work / f"{prefix}.urls").write_text(urls, encoding="utf-8")
        regenerate_output_from_yaml(str(work / f"{prefix}.yaml"), str(work), prefix, repo_path="o/r")
        return work

    def load_yaml(self, work: Path, prefix: str) -> dict[str, Any]:
        return yaml.safe_load((work / f"{prefix}.yaml").read_text(encoding="utf-8"))

    def insecure_outbound_tags(self, work: Path, prefix: str) -> set[str]:
        cfg = json.loads((work / f"{prefix}.json").read_text(encoding="utf-8"))
        return {o["tag"] for o in cfg["outbounds"]
                if isinstance(o.get("tls"), dict) and o["tls"].get("insecure")}


class CR41H2ImplicitHostIdentityTests(RegenerateCase):
    """CR4-1：h2 缺省 host 时 YAML 与 URI 回读必须得到同一身份签名。"""

    def _assert_insecure_survives(self, protocol: str) -> None:
        proxy = _h2_clash_proxy(protocol)
        node = parse_clash_proxy(proxy)
        assert node is not None
        url = node_to_url(node)
        self.assertTrue(url, f"{protocol} 应能生成订阅链接")
        work = self.regenerate("verified", {"x-insecure-explicit": True, "proxies": [proxy]}, url + "\n")
        regenerated = self.load_yaml(work, "verified")["proxies"][0]
        self.assertIs(regenerated.get("skip-cert-verify"), True,
                      f"{protocol}/h2 缺省 host 的显式证书豁免被身份签名不一致抹掉了")

    def test_vless_h2_without_host_keeps_explicit_insecure(self) -> None:
        self._assert_insecure_survives("vless")

    def test_vmess_h2_without_host_keeps_explicit_insecure(self) -> None:
        self._assert_insecure_survives("vmess")

    def test_trojan_h2_without_host_keeps_explicit_insecure(self) -> None:
        self._assert_insecure_survives("trojan")

    def test_h2_explicit_host_still_matches_uri_readback(self) -> None:
        proxy = _h2_clash_proxy("vless")
        proxy["h2-opts"] = {"path": ["/grpc"], "host": ["cdn.example.com"]}
        node = parse_clash_proxy(proxy)
        assert node is not None
        work = self.regenerate("verified", {"x-insecure-explicit": True, "proxies": [proxy]},
                               node_to_url(node) + "\n")
        self.assertIs(self.load_yaml(work, "verified")["proxies"][0].get("skip-cert-verify"), True)


class CR42LegacyHysteriaInsecureTests(RegenerateCase):
    """CR4-2：旧版产物里 hysteria/hysteria2 的 insecure=1 是链接生成器无条件写出的。"""

    HY2 = {"name": "hy2", "type": "hysteria2", "server": "hy2.example.com", "port": 443,
           "password": "pass", "sni": "hy2.example.com", "skip-cert-verify": True}
    HY = {"name": "hy", "type": "hysteria", "server": "hy.example.com", "port": 443,
          "auth-str": "auth", "up": "10 Mbps", "down": "50 Mbps",
          "sni": "hy.example.com", "skip-cert-verify": True}
    URLS = (
        "hysteria2://pass@hy2.example.com:443?sni=hy2.example.com&insecure=1#hy2\n"
        "hysteria://hy.example.com:443?auth=auth&peer=hy.example.com&insecure=1#hy\n"
    )

    def test_legacy_document_drops_unconditional_url_insecure(self) -> None:
        work = self.regenerate("global", {"proxies": [self.HY2, self.HY]}, self.URLS)
        by_name = {p["name"]: p for p in self.load_yaml(work, "global")["proxies"]}
        self.assertNotIn("skip-cert-verify", by_name["hy2"])
        self.assertNotIn("skip-cert-verify", by_name["hy"])
        self.assertEqual(self.insecure_outbound_tags(work, "global"), set())

    def test_marked_document_keeps_explicit_url_insecure(self) -> None:
        work = self.regenerate("global", {"x-insecure-explicit": True, "proxies": [self.HY2, self.HY]},
                               self.URLS)
        by_name = {p["name"]: p for p in self.load_yaml(work, "global")["proxies"]}
        self.assertIs(by_name["hy2"].get("skip-cert-verify"), True)
        self.assertIs(by_name["hy"].get("skip-cert-verify"), True)
        self.assertEqual(self.insecure_outbound_tags(work, "global"), {"hy2", "hy"})

    def test_legacy_document_still_inherits_insecure_for_other_protocols(self) -> None:
        proxy = {"name": "vless-tls", "type": "vless", "server": "v.example.com", "port": 443,
                 "uuid": UUID, "tls": True, "servername": "v.example.com"}
        url = (f"vless://{UUID}@v.example.com:443?security=tls&sni=v.example.com"
               "&allowInsecure=1&type=tcp#vless-tls\n")
        work = self.regenerate("global", {"proxies": [proxy]}, url)
        self.assertIs(self.load_yaml(work, "global")["proxies"][0].get("skip-cert-verify"), True)


class CR43PublishGuardTests(unittest.TestCase):
    """CR4-3：本轮 all 校验失败时，旧 all.* 无法确认或读取时必须中止发布。"""

    OLD_ALL = {
        "all.yaml": "old all.yaml\n",
        "all.txt": "old all.txt\n",
        "all.json": "old all.json\n",
        "all.urls": "old all.urls\n",
        "all.converter.md": "old all.converter.md\n",
    }

    def _prepare(self, *, data_branch: bool = True) -> tuple[Path, Path, Path, dict[str, str], str]:
        workflow = yaml.safe_load((ROOT / ".github/workflows/update.yml").read_text(encoding="utf-8"))
        step = next(s for s in workflow["jobs"]["update"]["steps"] if s.get("name") == "Commit & push")
        script = str(step["run"])

        root = Path(tempfile.mkdtemp(prefix="pr52-r4-wf-"))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        origin, work, seed = root / "origin.git", root / "work", root / "seed"
        runner_temp = root / "runner-temp"
        runner_temp.mkdir()

        env = dict(os.environ)
        env.update({
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_SYSTEM": os.devnull,
            "GIT_AUTHOR_NAME": "Test",
            "GIT_AUTHOR_EMAIL": "test@example.com",
            "GIT_COMMITTER_NAME": "Test",
            "GIT_COMMITTER_EMAIL": "test@example.com",
        })

        def git(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
            return subprocess.run(["git", *args], cwd=cwd, env=env, check=True,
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

        if data_branch:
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

        # 本轮产物：all.* 未通过校验
        for name in self.OLD_ALL:
            (work / "output" / name).write_text(f"new invalid {name}\n", encoding="utf-8")
        (work / "output/geo_cache.json").write_text('{"round":"new"}\n', encoding="utf-8")
        (work / "README.md").write_text("# updated\n", encoding="utf-8")
        return origin, work, runner_temp, env, script

    def _run(self, work: Path, runner_temp: Path, env: dict[str, str],
             script: str, shim: str | None) -> subprocess.CompletedProcess[str]:
        run_env = dict(env)
        run_env.update({"DEFAULT_BRANCH": "main", "RUNNER_TEMP": str(runner_temp)})
        if shim:
            real_git = shutil.which("git")
            bindir = work.parent / "shim-bin"
            bindir.mkdir(exist_ok=True)
            shim_path = bindir / "git"
            shim_path.write_text(f"#!/bin/sh\n{shim}\nexec {real_git} \"$@\"\n", encoding="utf-8")
            shim_path.chmod(0o755)
            run_env["PATH"] = f"{bindir}:{run_env['PATH']}"
        return subprocess.run(["bash", "-e", "-c", script], cwd=work, env=run_env,
                              capture_output=True, text=True, timeout=120)

    def _data_head(self, origin: Path) -> str:
        proc = subprocess.run(["git", "--git-dir", str(origin), "rev-parse", "refs/heads/data"],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout.strip()

    def _show(self, origin: Path, spec: str) -> str:
        proc = subprocess.run(["git", "--git-dir", str(origin), "show", spec],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout

    def test_restores_previous_all_when_fetch_and_show_succeed(self) -> None:
        origin, work, runner_temp, env, script = self._prepare()
        proc = self._run(work, runner_temp, env, script, shim=None)
        self.assertEqual(proc.returncode, 0, proc.stdout + "\n" + proc.stderr)
        for name, content in self.OLD_ALL.items():
            self.assertEqual(self._show(origin, f"refs/heads/data:output/{name}"), content, name)

    def test_aborts_when_data_branch_exists_but_fetch_fails(self) -> None:
        origin, work, runner_temp, env, script = self._prepare()
        before = self._data_head(origin)
        proc = self._run(work, runner_temp, env, script, shim=(
            'case "$*" in\n'
            '  "fetch --depth 1 origin data") echo "simulated fetch failure" >&2; exit 128;;\n'
            'esac\n'
        ))
        self.assertNotEqual(proc.returncode, 0, proc.stdout + "\n" + proc.stderr)
        self.assertIn("::error::", proc.stdout)
        self.assertEqual(self._data_head(origin), before)
        self.assertEqual(self._show(origin, "refs/heads/data:output/all.yaml"), self.OLD_ALL["all.yaml"])

    def test_aborts_when_previous_all_file_cannot_be_read(self) -> None:
        origin, work, runner_temp, env, script = self._prepare()
        before = self._data_head(origin)
        proc = self._run(work, runner_temp, env, script, shim=(
            'case "$*" in\n'
            '  "show FETCH_HEAD:output/all.yaml") echo "simulated read failure" >&2; exit 1;;\n'
            'esac\n'
        ))
        self.assertNotEqual(proc.returncode, 0, proc.stdout + "\n" + proc.stderr)
        self.assertIn("::error::", proc.stdout)
        self.assertEqual(self._data_head(origin), before)
        self.assertEqual(self._show(origin, "refs/heads/data:output/all.yaml"), self.OLD_ALL["all.yaml"])

    def test_publishes_normally_on_first_run_without_data_branch(self) -> None:
        origin, work, runner_temp, env, script = self._prepare(data_branch=False)
        proc = self._run(work, runner_temp, env, script, shim=None)
        self.assertEqual(proc.returncode, 0, proc.stdout + "\n" + proc.stderr)
        published_all = subprocess.run(
            ["git", "--git-dir", str(origin), "show", "refs/heads/data:output/all.yaml"],
            capture_output=True, text=True,
        )
        self.assertNotEqual(published_all.returncode, 0)


if __name__ == "__main__":
    unittest.main()
