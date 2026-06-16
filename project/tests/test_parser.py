"""测试解析器：用裸 assert + 参数化（第 10 章 pytest）。"""
import pytest

from logstats.parser import parse_line


def test_parse_valid():
    e = parse_line("2026-06-16T10:00:01 GET /api/users 200 0.045")
    assert e is not None
    assert e.method == "GET"
    assert e.path == "/api/users"
    assert e.status == 200
    assert e.duration == 0.045
    assert e.is_error is False


def test_parse_error_status():
    e = parse_line("2026-06-16T10:00:02 POST /api/login 401 0.120")
    assert e is not None
    assert e.is_error is True


@pytest.mark.parametrize("line", ["this is not a log line", "", "  ", "garbage 123"])
def test_parse_garbage_returns_none(line):
    assert parse_line(line) is None
