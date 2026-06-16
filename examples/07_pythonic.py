"""第 7 章 · Pythonic 惯用法 —— 可运行示例。

运行:  python examples/07_pythonic.py
重点:  推导式、生成器、with 上下文管理器、装饰器、切片。
"""
from contextlib import contextmanager
from functools import wraps
from itertools import islice

# 1) 推导式 (Java: stream().filter().map().collect())
nums = [1, 2, 3, 4, 5, 6]
squares = [n * n for n in nums if n % 2 == 0]      # list 推导
lookup = {n: n * n for n in nums}                  # dict 推导
print("推导式:", squares, lookup)

# 2) 生成器：惰性、可无限
def fib():
    a, b = 0, 1
    while True:
        yield b
        a, b = b, a + b
print("fib 前8:", list(islice(fib(), 8)))          # 不占无限内存

# 3) with：自动成对清理 (Java: try-with-resources)
@contextmanager
def timer(label: str):
    import time
    start = time.time()
    try:
        yield
    finally:
        print(f"  [{label}] {time.time() - start:.4f}s")

with timer("一段计算"):
    total = sum(i * i for i in range(100_000))     # 生成器表达式，省内存
print("sum of squares:", total)

# 4) 装饰器：高阶函数，立即生效 (Java 注解是被动元数据)
def repeat(times: int):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def ping(): print("  ping")
ping()

# 5) 切片：Java 没有对应物
s = "Hello, World"
seq = list(range(10))
print("slice:", s[7:], s[::-1], seq[2:8:2])        # 'World' 'dlroW ,olleH' [2,4,6]

# 6) enumerate / zip
for name, age in zip(["Alice", "Bob"], [30, 25]):
    print(f"  {name}: {age}")
