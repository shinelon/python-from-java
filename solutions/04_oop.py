"""第 4 章 练习参考答案 —— python solutions/04_oop.py 通过（纯标准库）。"""
from dataclasses import dataclass
from typing import Protocol


# 练习 4.1：不可变 Money + __add__（货币不匹配抛错）
@dataclass(frozen=True)
class Money:
    amount: float
    currency: str

    def __add__(self, other: "Money") -> "Money":
        if self.currency != other.currency:
            raise ValueError(f"currency mismatch: {self.currency} vs {other.currency}")
        return Money(self.amount + other.amount, self.currency)

assert Money(10, "USD") + Money(5, "USD") == Money(15, "USD")
try:
    Money(10, "USD") + Money(5, "EUR")
    raise AssertionError("should have raised ValueError")
except ValueError:
    pass


# 练习 4.2：frozen=True 使 Point 可哈希（自动 __hash__）
@dataclass(frozen=True)
class Point:
    x: int
    y: int

a, b = Point(1, 2), Point(1, 2)
assert a == b
assert len({a, b}) == 1                    # 可哈希且相等 → set 去重为 1


# 练习 4.3：Protocol（结构化类型，无需继承）
class Drawable(Protocol):
    def draw(self) -> None: ...

def render(d: Drawable) -> None:
    d.draw()

class Circle:
    def draw(self) -> None: pass
class Square:
    def draw(self) -> None: pass

render(Circle())                           # 结构匹配
render(Square())

print("第 4 章练习答案全部通过")
