"""测试统计逻辑。"""
from datetime import datetime

from logstats.models import LogEntry
from logstats.stats import summarize, top_slow


def _entry(status: int, duration: float) -> LogEntry:
    return LogEntry(datetime(2026, 6, 16, 10, 0), "GET", "/x", status, duration)


def test_summarize_basic():
    entries = [_entry(200, 0.1), _entry(200, 0.2), _entry(500, 0.3)]
    r = summarize(entries)
    assert r["total"] == 3
    assert r["status_codes"] == {200: 2, 500: 1}
    assert abs(r["error_rate"] - 1 / 3) < 1e-9
    assert abs(r["duration"]["mean"] - 0.2) < 1e-9


def test_summarize_empty_is_safe():
    r = summarize([])
    assert r["total"] == 0
    assert r["error_rate"] == 0.0
    assert r["duration"]["mean"] == 0.0


def test_top_slow_orders_and_limits():
    entries = [_entry(200, d) for d in [0.1, 0.5, 0.3, 0.9, 0.2]]
    slow = top_slow(entries, 2)
    assert [e.duration for e in slow] == [0.9, 0.5]
