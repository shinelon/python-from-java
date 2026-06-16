"""CLI 入口：argparse 子命令（第 6、9 章）。"""
from __future__ import annotations

import argparse
import json
import sys

from logstats.parser import iter_all
from logstats.stats import format_summary, summarize, top_slow


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="logstats", description="Analyze access logs (纯标准库)."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_stats = sub.add_parser("stats", help="show summary statistics")
    p_stats.add_argument("files", nargs="+", help="log files or glob patterns")
    p_stats.add_argument("--json", action="store_true", help="output as JSON")

    p_slow = sub.add_parser("top-slow", help="show slowest requests")
    p_slow.add_argument("files", nargs="+", help="log files or glob patterns")
    p_slow.add_argument("-n", type=int, default=5, help="number of entries")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        entries = list(iter_all(args.files))
    except OSError as e:
        print(f"error reading files: {e}", file=sys.stderr)
        return 1

    if args.cmd == "stats":
        report = summarize(entries)
        if args.json:
            # default=str 让 datetime 等可序列化
            print(json.dumps(report, ensure_ascii=False, indent=2, default=str))
        else:
            print(format_summary(report))
    elif args.cmd == "top-slow":
        for e in top_slow(entries, args.n):
            print(f"{e.duration:>7.3f}s  {e.status}  {e.method} {e.path}")
    return 0


if __name__ == "__main__":           # 第 6 章：入口守卫
    sys.exit(main())
