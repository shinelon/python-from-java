"""第 8 章 练习参考答案 —— python solutions/08_type_hints.py 通过。"""
from typing import Protocol, TypeVar


# 练习 8.1：按首字母分组（精确类型注解）
def group_by_initial(words: list[str]) -> dict[str, list[str]]:
    result: dict[str, list[str]] = {}
    for w in words:
        key = w[0].lower()
        result.setdefault(key, []).append(w)
    return result

assert group_by_initial(["apple", "avocado", "banana", "apricot"]) == {
    "a": ["apple", "avocado", "apricot"],
    "b": ["banana"],
}


# 练习 8.2：Closeable Protocol + 有界泛型
class Closeable(Protocol):
    def close(self) -> None: ...

T = TypeVar("T", bound=Closeable)

def with_resource(x: T) -> T:
    x.close()
    return x

class FakeFile:
    def __init__(self) -> None:
        self.closed = False
    def close(self) -> None:
        self.closed = True

f = FakeFile()
assert with_resource(f) is f
assert f.closed is True


# 练习 8.3：注解运行时不强制（要靠 mypy）
age: int = 30
age = "thirty"               # 运行时不报错（注解不强制）
assert age == "thirty"

def add(a: int, b: int) -> int:
    return a + b
assert add.__annotations__ == {"a": int, "b": int, "return": int}

print("第 8 章练习答案全部通过")
print("   （完整类型校验请运行：mypy solutions/08_type_hints.py）")
