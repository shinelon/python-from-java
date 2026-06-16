"""第 2 章 · 函数 —— 可运行示例（含经典陷阱）。

运行:  python examples/02_functions.py
重点:  可变默认参数陷阱、*args/**kwargs、闭包晚绑定。
"""
from functools import wraps

# 1) 默认参数 + 关键字传参 (Java 没有默认参数，靠重载)
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"
print(greet("Alice"))                     # Hello, Alice!
print(greet("Bob", greeting="Hi"))        # 关键字传参

# 2) ⚠️ 经典陷阱：可变默认参数在调用间共享
def add_bad(item, basket=[]):             # ❌ 默认值被所有调用共享
    basket.append(item)
    return basket
print("bad:", add_bad("a"), add_bad("b")) # ['a'] ['a','b']  ← 不是 ['b']

def add_good(item, basket=None):          # ✅ None 哨兵
    if basket is None:
        basket = []
    basket.append(item)
    return basket
print("good:", add_good("a"), add_good("b"))

# 3) *args / **kwargs
def log_call(*args, **kwargs):
    print("  positional:", args)          # tuple
    print("  keyword:", kwargs)           # dict
log_call(1, 2, name="x", active=True)

# 4) 多返回值 = tuple 解包 (Java 要造类/Record)
def min_max(nums):
    return min(nums), max(nums)
lo, hi = min_max([3, 1, 4, 1, 5])
print("min/max:", lo, hi)

# 5) ⚠️ 闭包晚绑定：lambda 捕获变量本身，循环结束后 i==2
funcs = [lambda: i for i in range(3)]
print("late binding:", [f() for f in funcs])      # [2, 2, 2]
funcs_ok = [lambda i=i: i for i in range(3)]      # 默认参数固化
print("fixed:", [f() for f in funcs_ok])          # [0, 1, 2]

# 6) 装饰器：函数是一等公民 (Java 靠函数式接口绕)
def shout(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return wrapper

@shout
def say(msg): return msg
print("decorated:", say("hello"))         # HELLO
