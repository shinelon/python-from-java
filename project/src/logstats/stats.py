"""统计：collections.Counter + 推导式（第 7、9 章）。"""
from __future__ import annotations

from collections import Counter
from collections.abc import Iterable
from statistics import mean, median

from logstats.models import LogEntry


def summarize(entries: Iterable[LogEntry]) -> dict:
    """生成统计摘要。物化一次以支持多次遍历。"""
    entries = list(entries)
    durations = [e.duration for e in entries]
    return {
        "total": len(entries),
        "status_codes": dict(Counter(e.status for e in entries)),
        # bool 求平均 = 错误比例（True=1, False=0）
        "error_rate": mean(e.is_error for e in entries) if entries else 0.0,
        "duration": {
            "mean": mean(durations) if durations else 0.0,
            "median": median(durations) if durations else 0.0,
        },
    }


def top_slow(entries: Iterable[LogEntry], n: int = 5) -> list[LogEntry]:
    """返回耗时最长的 n 条请求。"""
    return sorted(entries, key=lambda e: e.duration, reverse=True)[:n]


def format_summary(report: dict) -> str:
    """把摘要格式化成易读的文本报告。"""
    lines = [
        f"total requests: {report['total']}",
        f"error rate:     {report['error_rate']:.1%}",
        f"duration mean:  {report['duration']['mean']:.3f}s",
        f"duration p50:   {report['duration']['median']:.3f}s",
        "status codes:",
    ]
    for code in sorted(report["status_codes"]):
        lines.append(f"  {code}: {report['status_codes'][code]}")
    return "\n".join(lines)
