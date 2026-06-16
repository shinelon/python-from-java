"""第 13 章 练习参考答案 —— 贯穿项目的扩展功能（独立可运行）。

python solutions/13_project.py 通过。
完整项目见 project/，这里给出三个扩展的独立实现。
"""
import gzip
import os
import tempfile
from collections import Counter


# 练习 13.1：paths 子命令 —— Top N 路径
def top_paths(paths: list[str], n: int = 10) -> list[tuple[str, int]]:
    return Counter(paths).most_common(n)

sample = ["/api/users", "/api/users", "/api/orders", "/static/app.js", "/api/users"]
assert top_paths(sample, 2) == [("/api/users", 3), ("/api/orders", 1)]


# 练习 13.2：P95 百分位
def percentile(values: list[float], p: float) -> float:
    if not values:
        return 0.0
    s = sorted(values)
    idx = min(int(len(s) * p / 100), len(s) - 1)
    return s[idx]

durations = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
# 90% → idx = int(10*0.9)=9 → s[9] = 1.0
assert percentile(durations, 90) == 1.0
assert percentile(durations, 50) == 0.6      # idx=int(5.0)=5 → s[5]=0.6


# 练习 13.3：gzip 逐行读取（保持生成器语义）
def read_gzip_lines(path: str):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for line in f:
            yield line.rstrip()

with tempfile.TemporaryDirectory() as d:
    gz = os.path.join(d, "sample.log.gz")
    with gzip.open(gz, "wt", encoding="utf-8") as f:
        f.write("line one\nline two\nline three\n")
    assert list(read_gzip_lines(gz)) == ["line one", "line two", "line three"]

print("第 13 章练习答案全部通过")
