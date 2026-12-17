"""测试共用的 GitHub commits 分页假响应。"""
from __future__ import annotations

from typing import Any
from urllib.parse import parse_qs, urlsplit


def page_commits(url: str, body: Any) -> Any:
    """静态 /commits? 响应按 per_page/page 切片，模拟真实分页（短页后接空页）。"""
    if not isinstance(body, list) or "/commits?" not in url:
        return body
    query = parse_qs(urlsplit(url).query)
    page = int(query.get("page", ["1"])[0])
    per_page = int(query.get("per_page", ["100"])[0])
    if page == 1:
        return body[:per_page]
    # 满页视为还有下一页（继续返回同一满页），短页之后给空页模拟真实末页
    return body[:per_page] if len(body) >= per_page else []
