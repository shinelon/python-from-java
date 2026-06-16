"""第 4 章 · OOP —— 可运行示例。

运行:  python examples/04_oop.py
重点:  dataclass、Protocol、@property、dunder 运算符重载。
"""
from dataclasses import dataclass, field
from typing import Protocol
import math

# 1) dataclass：一行替代 Java record/POJO 样板
@dataclass(frozen=True)                   # frozen=True → 不可变 (像 record)
class Point:
    x: float
    y: float
    tags: list[str] = field(default_factory=list)   # 可变默认值的安全写法

p = Point(1, 2)
print("dataclass:", p, "| eq:", p == Point(1, 2))   # 自动 __repr__/__eq__

# 2) Protocol：结构化类型 ("有方法就算"，不用 implements)
class Drawable(Protocol):
    def draw(self) -> str: ...

class Circle:
    def draw(self) -> str: return "○"      # 不写 (Drawable)
class Square:
    def draw(self) -> str: return "□"

def render(d: Drawable) -> str:            # 任何有 draw() 的对象都能传
    return d.draw()
print("Protocol:", render(Circle()), render(Square()))

# 3) @property：把方法当属性访问 (替代 Java getter)
class Circle2:
    def __init__(self, radius: float):
        self.radius = radius
    @property
    def area(self) -> float:               # 访问 c.area 不加括号
        return math.pi * self.radius ** 2
print("area:", f"{Circle2(3).area:.2f}")

# 4) dunder：运算符重载 (Java 几乎不支持)
@dataclass
class Vec:
    x: float
    y: float
    def __add__(self, other: "Vec") -> "Vec":       # a + b
        return Vec(self.x + other.x, self.y + other.y)
    def __abs__(self) -> float:                     # abs(v)
        return math.hypot(self.x, self.y)
    def __repr__(self) -> str:
        return f"Vec({self.x}, {self.y})"

v = Vec(1, 2) + Vec(3, 4)                  # Vec(4, 6)
print("运算符重载:", v, "| len:", abs(v))

# 5) 封装：没有真 private，只有约定
class Account:
    def __init__(self, balance: float):
        self._internal = balance           # 约定私有 (能访问但"你不该")
        self.__secret = "pin"              # name mangling → _Account__secret
acc = Account(100)
print("约定私有 _internal:", acc._internal)
print("mangling 后仍可达:", acc._Account__secret)
