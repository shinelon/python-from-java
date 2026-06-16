"""logstats — 纯标准库实现的访问日志分析 CLI。

贯穿《Python for Java Developers》教程的项目，串联 dataclass、生成器、
类型提示、异常处理、argparse、pytest 等知识点。
"""
from logstats.models import LogEntry
from logstats.parser import iter_all, iter_entries, parse_line
from logstats.stats import summarize, top_slow

__all__ = [
    "LogEntry",
    "parse_line",
    "iter_entries",
    "iter_all",
    "summarize",
    "top_slow",
]
__version__ = "0.1.0"
