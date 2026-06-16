"""第 9 章 · 标准库对照速查 —— 可运行示例。

运行:  python examples/09_stdlib.py
对照:  java.util / java.time / java.nio.file / java.util.regex / Jackson 等。
"""
import json
import re
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from itertools import chain, groupby, product
from pathlib import Path

# 1) collections ↔ java.util
print("Counter:", Counter("abracadabra").most_common(2))   # [('a', 5), ('b', 2)]
groups = defaultdict(list)
for k, v in [("a", 1), ("b", 2), ("a", 3)]:
    groups[k].append(v)                                    # 缺 key 自动建 []
print("defaultdict:", dict(groups))

# 2) datetime ↔ java.time
now = datetime.now(timezone.utc)                          # aware (推荐，带时区)
tomorrow = date.today() + timedelta(days=1)
print("datetime:", now.strftime("%Y-%m-%d %H:%M UTC"), "| 明天:", tomorrow)

# 3) pathlib ↔ java.nio.file
print("当前目录 .py 文件:", sorted(p.name for p in Path(".").glob("*.py"))[:3], "...")
# 路径拼接用 / (不要用字符串 +)
target = Path("docs") / "index.md"
print("path 拼接:", target, "| 是否存在:", target.exists())

# 4) re ↔ java.util.regex (用 r 原始字符串避免转义地狱)
print("findall:", re.findall(r"\d+", "a1b22c333"))        # ['1', '22', '333']
print("sub:", re.sub(r"\s+", "-", "a  b   c"))            # a-b-c

# 5) json ↔ Jackson
data = {"name": "小明", "score": 95}
text = json.dumps(data, ensure_ascii=False)               # 中文不转义
print("json dumps:", text, "| loads:", json.loads(text))

# 6) itertools ↔ Stream
print("chain:", list(chain([1, 2], [3, 4])))              # [1,2,3,4]
print("product:", list(product("AB", "12")))              # 笛卡尔积

# groupby 注意：只分相邻相同段，需先排序
rows = sorted([("a", 1), ("b", 2), ("a", 3)], key=lambda r: r[0])
grouped = {k: [r[1] for r in g] for k, g in groupby(rows, key=lambda r: r[0])}
print("groupby:", grouped)                                 # {'a': [1, 3], 'b': [2]}
