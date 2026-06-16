"""第 9 章 练习参考答案 —— python solutions/09_stdlib.py 通过。"""
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

# 练习 9.1：pathlib 统计 docs 下所有 .md 的总行数
docs = Path(__file__).resolve().parent.parent / "docs"
if docs.is_dir():
    total_lines = sum(
        len(p.read_text(encoding="utf-8").splitlines())
        for p in docs.glob("*.md")
    )
    assert total_lines > 0
    print(f"  docs/*.md 总行数: {total_lines}")


# 练习 9.2：Counter 统计单词频率
text = "To be or not to be, that is the question."
words = re.findall(r"[a-z]+", text.lower())
counts = Counter(words)
assert counts["to"] == 2
assert counts["be"] == 2
print("  most_common(3):", counts.most_common(3))


# 练习 9.3：subprocess 安全用法（用 python --version 演示，避免网络依赖）
r = subprocess.run(
    [sys.executable, "--version"],
    capture_output=True, text=True, check=True,
)
assert r.returncode == 0
assert "Python" in r.stdout
print("  subprocess:", r.stdout.strip())

print("第 9 章练习答案全部通过")
