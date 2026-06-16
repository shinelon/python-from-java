"""第 7 章 练习参考答案 —— python solutions/07_pythonic.py 通过。"""
import os
import tempfile
from contextlib import contextmanager
from functools import wraps
from itertools import islice

# 练习 7.1：字典推导式
words = ["apple", "banana", "cherry"]
result = {w: len(w) for w in words if len(w) > 5}
assert result == {"banana": 6, "cherry": 6}


# 练习 7.2：无限斐波那契生成器 + islice
def fib():
    a, b = 0, 1
    while True:
        yield b
        a, b = b, a + b

assert list(islice(fib(), 10)) == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]


# 练习 7.3：带参 retry 装饰器
def retry(times=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
            raise last_exc
        return wrapper
    return decorator

calls = {"n": 0}
@retry(times=3)
def flaky():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ValueError("fail")
    return "ok"
assert flaky() == "ok"
assert calls["n"] == 3


# 练习 7.4：cd 上下文管理器（异常时也恢复）
@contextmanager
def cd(path):
    old = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)

with tempfile.TemporaryDirectory() as d:
    target = os.path.realpath(d)
    before = os.getcwd()
    with cd(d):
        assert os.path.realpath(os.getcwd()) == target
    assert os.getcwd() == before               # 退出后恢复

print("第 7 章练习答案全部通过")
