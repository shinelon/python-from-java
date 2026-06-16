"""第 12 章 · 常见陷阱 —— 可运行示例（反 Java 习惯清单）。

运行:  python examples/12_gotchas.py
每条给 ❌ 反例 → ✅ 正解，直接看输出对比。
"""
import math

print("== 1) 判 None 用 is，不是 ==")
x = None
# ❌ if x == None:
# ✅
print("  x is None:", x is None)

print("== 2) 不要 for i in range(len(xs)) ==")
xs = ["a", "b", "c"]
# ❌ for i in range(len(xs)): print(xs[i])
for i, v in enumerate(xs):       # ✅
    print(f"  {i}: {v}")

print("== 3) 可变默认参数用 None 哨兵 ==")
def bad(item, acc=[]):           # ❌ acc 在调用间共享
    acc.append(item); return acc
def good(item, acc=None):        # ✅
    if acc is None: acc = []
    acc.append(item); return acc
print("  bad:", bad(1), bad(2))   # [1] [1,2]
print("  good:", good(1), good(2))

print("== 4) 大量字符串拼接用 join ==")
words = ["a", "b", "c", "d"]
# ❌ s = ""; for w in words: s += w
print("  join:", "".join(words))  # ✅ 一次拼接

print("== 5) lambda 晚绑定 ==")
funcs = [lambda: i for i in range(3)]            # ❌ → [2,2,2]
funcs_ok = [lambda i=i: i for i in range(3)]     # ✅ 默认参数固化
print("  late:", [f() for f in funcs], "| fixed:", [f() for f in funcs_ok])

print("== 6) 浮点别直接比相等 ==")
# ❌ 0.1 + 0.2 == 0.3  → False
print("  精确比较:", 0.1 + 0.2 == 0.3,
      "| isclose:", math.isclose(0.1 + 0.2, 0.3))

print("== 7) if x: 而非 if x == True ==")
ok = 1
# ❌ if ok == True:   (1 == True 为真，隐式数值比较)
print("  truthiness:", "yes" if ok else "no")   # ✅

print("== 8) 命名用 snake_case，不是 camelCase ==")
# ❌ def calculateTotal(): ...
def calculate_total() -> int:    # ✅
    return 42
print("  snake_case:", calculate_total())

print("\n记住：发现自己在'翻译 Java'，停下来查更 Pythonic 的写法——通常都有。")
