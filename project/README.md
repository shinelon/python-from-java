# logstats — 贯穿项目

《Python for Java Developers》教程的贯穿项目：一个**纯标准库**实现的访问日志分析 CLI，串联 dataclass、生成器、类型提示、异常处理、`argparse`、`pytest`。

## 运行

```bash
cd project
uv sync                         # 安装项目 + 开发依赖（首次）
uv run logstats stats sample.log
uv run logstats stats sample.log --json
uv run logstats top-slow sample.log -n 3
uv run pytest                   # 跑测试
```

> 没有 uv：`pip install -e ".[dev]"` 后 `logstats ...` / `pytest`，或直接 `python -m logstats.cli stats sample.log`。

## 日志格式

每行 `<时间戳> <方法> <路径> <状态码> <耗时秒>`，如：

```
2026-06-16T10:00:01 GET /api/users 200 0.045
```

无法解析的行会被静默跳过（容错）。

## 结构

```
project/
├── pyproject.toml              # 依赖 + [project.scripts] + pytest 配置
├── sample.log
├── src/logstats/
│   ├── __init__.py
│   ├── models.py               # LogEntry dataclass
│   ├── parser.py               # 正则解析 + 生成器逐行读
│   ├── stats.py                # 统计 + 格式化
│   └── cli.py                  # argparse 子命令 + main()
└── tests/
    ├── test_parser.py
    └── test_stats.py
```
