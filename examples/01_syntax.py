"""第 1 章 · 语法快速对照 —— 可运行示例。

运行:  python examples/01_syntax.py
对照:  Java 的变量声明、控制流、字符串、集合、switch。
"""
# 1) 动态类型，无需声明 (Java: String name = "Alice"; int age = 30;)
name = "Alice"
age = 30
print(f"{name} is {age} years old")      # f-string (Java: String.format)

# 2) 没有 ++/--，用 +=
count = 0
count += 1

# 3) if / elif / else
score = 85
grade = "A" if score >= 90 else "B" if score >= 60 else "C"
print("grade:", grade)

# 4) for-in + enumerate (替代 Java 的 for(i=0;i<n;i++))
for i, fruit in enumerate(["apple", "banana", "cherry"]):
    print(f"  {i}: {fruit}")

# 5) match-case (Python 3.10+ 的 switch)
def http_status(code: int) -> str:
    match code:
        case 200: return "OK"
        case 404: return "Not Found"
        case _:   return "Unknown"       # _ 通配
print("status:", http_status(200), http_status(500))

# 6) 集合四件套
nums = [1, 2, 3]                          # list  ~ ArrayList
lookup = {"a": 1, "b": 2}                # dict  ~ HashMap
unique = {1, 1, 2, 3}                    # set   ~ HashSet (自动去重)
point = (10, 20)                         # tuple ~ 不可变
print("set 去重:", unique)               # {1, 2, 3}
print("dict 取值:", lookup["a"])         # 1 (不是 lookup.get("a"))
