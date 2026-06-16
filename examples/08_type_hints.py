"""第 8 章 · 类型提示 —— 可运行示例。

运行:  python examples/08_type_hints.py
重点:  注解运行时不强制、泛型、Optional、Callable、Protocol、TypeVar。
验证:  pip install mypy && mypy examples/08_type_hints.py (看静态检查抓错)
"""
from collections.abc import Callable
from typing import Protocol, TypeVar

# 1) 注解是元数据，运行时不强制 (要静态检查靠 mypy/pyright)
def greet(name: str, times: int = 1) -> str:
    return f"Hi {name}! " * times
print(greet.__annotations__)               # {'name': str, 'times': int, 'return': str}
# greet("x", "不是数字")  ← 运行能跑，但 mypy 会报错

# 2) 容器泛型 (3.9+ 直接小写)
def top(items: list[tuple[str, int]], n: int) -> list[tuple[str, int]]:
    return sorted(items, key=lambda x: x[1], reverse=True)[:n]
print("top:", top([("a", 3), ("b", 1), ("c", 2)], 2))

# 3) Optional / 联合类型 X | Y (3.10+)
def find(uid: int) -> str | None:
    return "Alice" if uid == 1 else None
print("find:", find(1), find(2))

# 4) Callable：函数的类型 (Java: Function<T,R>)
def apply(f: Callable[[int, int], int], a: int, b: int) -> int:
    return f(a, b)
print("apply:", apply(lambda x, y: x + y, 2, 3))

# 5) TypeVar：自定义泛型 (Java: <T>)
T = TypeVar("T")
def first(items: list[T]) -> T:
    return items[0]
print("first int:", first([1, 2, 3]), "| first str:", first(["a", "b"]))

# 6) Protocol：结构化类型 (静态检查层面"鸭子类型")
class Quackable(Protocol):
    def quack(self) -> str: ...

class Duck:
    def quack(self) -> str: return "quack"     # 不写 (Quackable)

def make_sound(x: Quackable) -> str:
    return x.quack()
print("protocol:", make_sound(Duck()))

# 说明：运行时 Protocol 不阻止你传入任意对象；它的价值在 mypy/pyright 的静态检查。
