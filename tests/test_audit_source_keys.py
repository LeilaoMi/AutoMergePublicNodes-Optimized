import asyncio
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

from core.fetcher import FetchResult
from core.generator import write_outputs
from core.parser import Node
from tools.audit_sources import audit
from tools.health_report import build_health_report


def _dead_results(sources, concurrency=30, timeout=15, **kwargs):
    async def fake():
        return [
            FetchResult(source=s, success=False, nodes=[], error="dead", duration=0.0)
            for s in sources
        ]

    return fake()


class AuditSourceKeyTests(unittest.TestCase):
    def test_same_name_new_url_does_not_inherit_dead_count(self):
        with tempfile.TemporaryDirectory() as d:
            sources_path = Path(d) / "sources.yaml"
            sources_path.write_text(
                yaml.safe_dump(
                    {"sources": [{"url": "https://new.example/sub", "name": "same", "kind": "url"}]},
                    sort_keys=False,
                ),
                encoding="utf-8",
            )
            output = Path(d) / "source_audit.json"
            output.write_text(
                json.dumps(
                    {
                        "sources": [
                            {"name": "same", "url": "https://old.example/sub", "consecutive_dead": 9}
                        ]
                    }
                ),
                encoding="utf-8",
            )
            with patch("tools.audit_sources.fetch_all", _dead_results):
                asyncio.run(audit(str(sources_path), str(output)))
            row = json.loads(output.read_text(encoding="utf-8"))["sources"][0]
            self.assertEqual(row["consecutive_dead"], 1)

    def test_empty_names_do_not_share_dead_count(self):
        with tempfile.TemporaryDirectory() as d:
            sources_path = Path(d) / "sources.yaml"
            sources_path.write_text(
                yaml.safe_dump(
                    {
                        "sources": [
                            {"url": "https://a.example/sub", "kind": "url"},
                            {"url": "https://b.example/sub", "kind": "url"},
                        ]
                    },
                    sort_keys=False,
                ),
                encoding="utf-8",
            )
            output = Path(d) / "source_audit.json"
            output.write_text(
                json.dumps(
                    {
                        "sources": [
                            {"name": "", "url": "https://a.example/sub", "consecutive_dead": 7}
                        ]
                    }
                ),
                encoding="utf-8",
            )
            with patch("tools.audit_sources.fetch_all", _dead_results):
                asyncio.run(audit(str(sources_path), str(output)))
            rows = json.loads(output.read_text(encoding="utf-8"))["sources"]
            counts = {row["url"]: row["consecutive_dead"] for row in rows}
            self.assertEqual(counts, {"https://a.example/sub": 8, "https://b.example/sub": 1})


class HealthReportDisabledSourceTests(unittest.TestCase):
    @staticmethod
    def _write_outputs(out: Path, enabled: bool) -> tuple[Path, Path]:
        node = Node("vless", "n", "1.2.3.4", 443, {"uuid": "u"})
        write_outputs([node], str(out), prefix="verified", repo_path="o/r")
        write_outputs([node], str(out), prefix="all", repo_path="o/r")
        stats = {
            "source_scores": {
                "dead-source": {
                    "score": 0.0,
                    "recommendation": "disable-candidate",
                    "tested": 0,
                    "pass_rate": None,
                    "parsed_nodes": 0,
                    "consecutive_dead": 200,
                }
            }
        }
        (out / "stats.json").write_text(json.dumps(stats), encoding="utf-8")
        dead = {
            "name": "dead-source",
            "url": "https://dead.example/sub",
            "consecutive_dead": 200,
            "nodes": 0,
        }
        (out / "source_audit.json").write_text(
            json.dumps({"sources": [dead]}), encoding="utf-8"
        )
        cleanup = {
            "summary": {"disable": 1, "downweight": 0, "prefer": 0, "observe": 1},
            "suggestions": {
                "disable": [{"name": "dead-source", "url": "https://dead.example/sub"}],
                "downweight": [],
                "prefer": [],
                "observe": [],
            },
        }
        (out / "source_cleanup_suggestions.json").write_text(
            json.dumps(cleanup), encoding="utf-8"
        )
        sources_path = Path(out).parent / "sources.yaml"
        sources_path.write_text(
            yaml.safe_dump(
                {
                    "sources": [
                        {
                            "url": "https://dead.example/sub",
                            "name": "dead-source",
                            "kind": "url",
                            "enabled": enabled,
                        },
                        {
                            "url": "https://alive.example/sub",
                            "name": "alive",
                            "kind": "url",
                        },
                    ]
                },
                sort_keys=False,
            ),
            encoding="utf-8",
        )
        return out, sources_path

    def test_disabled_source_does_not_keep_report_warning(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "output"
            out.mkdir()
            out, sources_path = self._write_outputs(out, enabled=False)
            report = build_health_report(str(out), "verified", sources_path=str(sources_path))
        self.assertTrue(report["ok"])
        self.assertEqual(report["status"], "ok")
        self.assertEqual(report["source_cleanup"]["dead_2_plus_count"], 0)
        self.assertEqual(report["source_cleanup"]["disable_count"], 0)
        self.assertEqual(report["alerts"]["source_cleanup_disable_suggestions"], [])
        self.assertEqual(report["alerts"]["source_disable_candidates"], [])

    def test_enabled_dead_source_still_warns(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "output"
            out.mkdir()
            out, sources_path = self._write_outputs(out, enabled=True)
            report = build_health_report(str(out), "verified", sources_path=str(sources_path))
        self.assertEqual(report["status"], "warning")
        self.assertEqual(report["source_cleanup"]["dead_2_plus_count"], 1)
        self.assertEqual(report["source_cleanup"]["disable_count"], 1)
        self.assertEqual(len(report["alerts"]["source_cleanup_disable_suggestions"]), 1)
        self.assertEqual(len(report["alerts"]["source_disable_candidates"]), 1)


class HealthReportStaleStatsTests(unittest.TestCase):
    def test_removed_source_in_stale_stats_is_not_a_disable_candidate(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "output"
            out.mkdir()
            out, sources_path = HealthReportDisabledSourceTests._write_outputs(out, enabled=False)
            sources_path.write_text(
                yaml.safe_dump(
                    {
                        "sources": [
                            {
                                "url": "https://alive.example/sub",
                                "name": "alive",
                                "kind": "url",
                            }
                        ]
                    },
                    sort_keys=False,
                ),
                encoding="utf-8",
            )
            report = build_health_report(str(out), "verified", sources_path=str(sources_path))
        self.assertTrue(report["ok"])
        self.assertEqual(report["status"], "ok")
        self.assertEqual(report["source_cleanup"]["dead_2_plus_count"], 0)
        self.assertEqual(report["source_cleanup"]["disable_count"], 0)
        self.assertEqual(report["alerts"]["source_cleanup_disable_suggestions"], [])
        self.assertEqual(report["alerts"]["source_disable_candidates"], [])

    def test_unusable_config_does_not_clear_warnings(self):
        cases = {
            "empty_file": "",
            "non_dict": "- not-a-mapping\n",
            "missing_sources": "foo: bar\n",
        }
        for label, content in cases.items():
            with self.subTest(label=label), tempfile.TemporaryDirectory() as d:
                out = Path(d) / "output"
                out.mkdir()
                out, sources_path = HealthReportDisabledSourceTests._write_outputs(out, enabled=True)
                sources_path.write_text(content, encoding="utf-8")
                report = build_health_report(str(out), "verified", sources_path=str(sources_path))
                self.assertEqual(report["status"], "warning")
                self.assertEqual(report["source_cleanup"]["dead_2_plus_count"], 1)
                self.assertEqual(report["source_cleanup"]["disable_count"], 1)
                self.assertEqual(len(report["alerts"]["source_cleanup_disable_suggestions"]), 1)
                self.assertEqual(len(report["alerts"]["source_disable_candidates"]), 1)


if __name__ == "__main__":
    unittest.main()
