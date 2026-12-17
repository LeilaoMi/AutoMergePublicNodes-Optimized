"""Source.resolved_url 百分号编码被当日期模板改写的回归测试（先红后绿）。

`resolved_url` 旧实现对任何含 `%` 的 URL 都调 `strftime`，普通百分号编码因此被吞：
`a%20b` → 20 宽的 "Dec" 填充、`%E4%B8%AD` → `%E4December8ThursdayD`。
日期模板只属于 `kind="dynamic"` 的源，其余源的 `%` 必须原样保留。
"""
from __future__ import annotations

import asyncio
import datetime
import sys
import tempfile
import unittest
from collections.abc import Callable
from pathlib import Path
from unittest.mock import patch

import aiohttp
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.fetcher import Source, fetch_source, load_sources

BEIJING = datetime.timezone(datetime.timedelta(hours=8))


def _beijing_now() -> datetime.datetime:
    return datetime.datetime.now(BEIJING)


class _BeijingClockMixin(unittest.TestCase):
    def assert_source_expands_to(self, expected_for: Callable[[datetime.datetime], str], source: Source) -> str:
        """按北京时间展开；跨零点时前后两次取值都算对。"""
        before = expected_for(_beijing_now())
        actual = source.resolved_url
        after = expected_for(_beijing_now())
        self.assertIn(actual, {before, after})
        return str(actual)

    def assert_expands_to(self, expected_for: Callable[[datetime.datetime], str], template: str) -> str:
        return self.assert_source_expands_to(expected_for, Source(url=template, kind="dynamic"))


class NonDynamicPercentUrlTests(unittest.TestCase):
    """非 dynamic 源一律不展开，`%` 一个都不能少。"""

    def test_encoded_space_is_not_rewritten(self) -> None:
        url = "https://example.com/a%20b/sub.txt"
        self.assertEqual(Source(url=url).resolved_url, url)

    def test_encoded_utf8_path_is_not_rewritten(self) -> None:
        url = "https://example.com/%E4%B8%AD%E6%96%87/nodes.txt"
        self.assertEqual(Source(url=url).resolved_url, url)

    def test_encoded_slash_and_hash_are_not_rewritten(self) -> None:
        url = "https://example.com/a%2Fb%23c.txt"
        self.assertEqual(Source(url=url, kind="url").resolved_url, url)

    def test_date_like_template_on_url_kind_is_not_expanded(self) -> None:
        url = "https://example.com/%Y/%m/%d/nodes.txt"
        self.assertEqual(Source(url=url, kind="url").resolved_url, url)

    def test_list_kind_is_not_expanded(self) -> None:
        url = "https://example.com/list%20a.txt"
        self.assertEqual(Source(url=url, kind="list").resolved_url, url)

    def test_fetch_source_requests_the_unmodified_url(self) -> None:
        url = "https://example.com/a%20b/sub.txt"
        requested: list[str] = []

        async def _fake_fetch(session: object, candidate: str, timeout: int = 15, retries: int = 2):
            requested.append(candidate)
            return True, "vless://11111111-1111-1111-1111-111111111111@example.com:443#n", 8

        async def _run():
            with patch("core.fetcher._fetch_one", _fake_fetch):
                async with aiohttp.ClientSession() as session:
                    return await fetch_source(session, Source(url=url, name="pct"))

        result = asyncio.run(_run())
        self.assertTrue(result.success, result.error)
        self.assertEqual(requested, [url])


class DynamicTemplateTests(_BeijingClockMixin):
    """dynamic 源保持原有按当前日期展开的行为。"""

    def test_date_template_expands(self) -> None:
        template = "https://example.com/%Y/%m/%d/nodes.txt"
        self.assert_expands_to(
            lambda now: f"https://example.com/{now:%Y/%m/%d}/nodes.txt",
            template,
        )

    def test_compact_date_template_expands(self) -> None:
        template = "https://example.com/sub-%Y%m%d.txt"
        self.assert_expands_to(lambda now: f"https://example.com/sub-{now:%Y%m%d}.txt", template)

    def test_date_template_with_encoded_space_keeps_the_escape(self) -> None:
        template = "https://example.com/%Y/%m/%d/a%20b.txt"
        actual = self.assert_expands_to(
            lambda now: f"https://example.com/{now:%Y/%m/%d}/a%20b.txt",
            template,
        )
        self.assertIn("%20", actual)
        self.assertNotIn("  ", actual)

    def test_date_template_with_encoded_utf8_path_keeps_the_escape(self) -> None:
        template = "https://example.com/%Y/%E4%B8%AD.txt"
        actual = self.assert_expands_to(lambda now: f"https://example.com/{now:%Y}/%E4%B8%AD.txt", template)
        self.assertIn("%E4%B8%AD", actual)

    def test_date_template_with_literal_percent_keeps_the_escape(self) -> None:
        template = "https://example.com/%Y/100%25.txt"
        actual = self.assert_expands_to(lambda now: f"https://example.com/{now:%Y}/100%25.txt", template)
        self.assertIn("100%25", actual)

    def test_date_directive_followed_by_hex_digit_expands(self) -> None:
        template = "https://example.com/%Y%m%d01.txt"
        self.assert_expands_to(lambda now: f"https://example.com/{now:%Y%m%d}01.txt", template)

    def test_dynamic_source_without_date_directive_is_unchanged(self) -> None:
        url = "https://example.com/a%20b.txt"
        self.assertEqual(Source(url=url, kind="dynamic").resolved_url, url)

    def test_dynamic_source_expands_hour(self) -> None:
        template = "https://example.com/%Y-%m-%dT%H.txt"
        self.assert_expands_to(lambda now: f"https://example.com/{now:%Y-%m-%d}T{now:%H}.txt", template)


class LoadSourcesKindTests(_BeijingClockMixin):
    """YAML 里的 kind 决定是否展开，不能只看 URL 里有没有 `%`。"""

    def test_kind_from_yaml_decides_expansion(self) -> None:
        encoded = "https://example.com/a%20b.txt"
        template = "https://example.com/%Y/%m/%d/nodes.txt"
        config = {
            "sources": [
                {"url": encoded, "name": "encoded", "kind": "url"},
                {"url": template, "name": "dynamic", "kind": "dynamic"},
            ]
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sources.yaml"
            path.write_text(yaml.safe_dump(config), encoding="utf-8")
            sources = {src.name: src for src in load_sources(str(path))}

        self.assertEqual(sources["encoded"].kind, "url")
        self.assertEqual(sources["encoded"].resolved_url, encoded)
        self.assertEqual(sources["dynamic"].kind, "dynamic")
        self.assert_source_expands_to(
            lambda now: f"https://example.com/{now:%Y/%m/%d}/nodes.txt",
            sources["dynamic"],
        )


if __name__ == "__main__":
    unittest.main()
