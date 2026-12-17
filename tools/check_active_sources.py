#!/usr/bin/env python3
"""推送前复核 sources.yaml 的活跃源数量没有超过上限。

自动发现工具只在运行开始时按"当时的配置"算一次名额；rebase 可能把并发维护者的
新增并进来，让结果越过自设的活跃源上限。所以推送前要按 rebase 后的配置再数一遍。

路径与 `tools/discover_new_sources.py` 一样写死在仓库根：这个检查只在本仓库根部
运行，CLI 传路径会把仓库写穿（SonarCloud 也把它当 path injection）。

退出码 0 = 未超限；非 0 = 超限或配置读不出来（不允许推超限配置）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.discovery import (
    DiscoveryPolicy,
    count_active_sources,
    load_sources_entries,
    sources_list_is_valid,
)

SOURCES_PATH = Path("config/sources.yaml")


def main() -> None:
    parser = argparse.ArgumentParser(description="复核活跃源数量未超过上限")
    parser.add_argument(
        "--max-active-sources",
        type=int,
        default=DiscoveryPolicy().max_active_sources,
        help="活跃源上限，默认与发现工具的 DiscoveryPolicy.max_active_sources 一致",
    )
    args = parser.parse_args()

    try:
        config_text = SOURCES_PATH.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"::error::读取 {SOURCES_PATH} 失败：{exc}", file=sys.stderr)
        raise SystemExit(1) from None
    if not sources_list_is_valid(config_text):
        # 解析不出来时不能当成 0 个源放行
        print(f"::error::{SOURCES_PATH} 里没有可解析的 sources 列表，无法核对活跃源数量", file=sys.stderr)
        raise SystemExit(1)

    active = count_active_sources(load_sources_entries(config_text))
    if active > args.max_active_sources:
        print(
            f"::error::活跃源 {active} 个，超过上限 {args.max_active_sources}，停止推送",
            file=sys.stderr,
        )
        raise SystemExit(1)
    print(f"活跃源 {active} 个（上限 {args.max_active_sources}）")


if __name__ == "__main__":
    main()
