"""第 2 章 练习参考答案 —— python solutions/02_functions.py 通过。"""

# 练习 2.1：修复可变默认参数陷阱
def register(name: str, tags: list[str] | None = None) -> dict:
    if tags is None:
        tags = []
    tags.append("default")
    return {"name": name, "tags": tags}

assert register("a")["tags"] == ["default"]
assert register("b")["tags"] == ["default"]          # 不再共享
assert register("c", ["x"])["tags"] == ["x", "default"]


# 练习 2.2：compose —— 体会函数是一等公民
def compose(f, g):
    def h(x):
        return f(g(x))
    return h

add_one = lambda x: x + 1
double = lambda x: x * 2
f = compose(double, add_one)                          # double(add_one(x))
assert f(3) == 8


# 练习 2.3：晚绑定修复
bad = [lambda: i for i in range(3)]
assert [f() for f in bad] == [2, 2, 2]                 # 捕获变量 i 本身

fixed1 = [lambda i=i: i for i in range(3)]            # 默认参数固化
assert [f() for f in fixed1] == [0, 1, 2]

# 修复二：闭包工厂
def make(i):
    return lambda: i
fixed2 = [make(i) for i in range(3)]
assert [f() for f in fixed2] == [0, 1, 2]

print("第 2 章练习答案全部通过")
