"""解析：正则提取 + 生成器逐行读取（第 5、7、9 章）。"""
from __future__ import annotations

import re
from collections.abc import Iterator
from datetime import datetime
from pathlib import Path

from logstats.models import LogEntry

# 命名分组正则；用 r 原始字符串避免转义地狱（第 9 章）
LOG_RE = re.compile(
    r"(?P<ts>\S+)\s+(?P<method>\w+)\s+(?P<path>\S+)"
    r"\s+(?P<status>\d{3})\s+(?P<duration>[\d.]+)"
)


def parse_line(line: str) -> LogEntry | None:
    """解析一行日志。无法解析时返回 None（不抛异常，容错跳过脏行）。"""
    m = LOG_RE.search(line)
    if not m:
        return None
    try:
        return LogEntry(
            timestamp=datetime.fromisoformat(m["ts"]),
            method=m["method"],
            path=m["path"],
            status=int(m["status"]),
            duration=float(m["duration"]),
        )
    except (ValueError, KeyError):
        return None


def iter_entries(path: Path) -> Iterator[LogEntry]:
    """生成器：逐行解析单个文件，不一次性载入内存（适合大文件）。"""
    with path.open(encoding="utf-8") as f:        # with 自动关闭（第 7 章）
        for line in f:
            entry = parse_line(line)
            if entry is not None:
                yield entry                        # 惰性产出


def iter_all(patterns: list[str]) -> Iterator[LogEntry]:
    """生成器：按 glob 模式收集多个文件的日志条目。"""
    for pattern in patterns:
        for path in Path(".").glob(pattern):
            yield from iter_entries(path)          # yield from 委托子生成器
