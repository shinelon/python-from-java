"""第 1 章 练习参考答案 —— python solutions/01_syntax.py 无报错即通过。"""

# 练习 1.1：Pythonic 拼接（生成器表达式 + str.join + truthiness 过滤 None）
def join_upper(names: list[str | None]) -> str:
    return ", ".join(name.upper() for name in names if name)

assert join_upper(["a", "b", None, "c"]) == "A, B, C"
assert join_upper([None, None]) == ""
assert join_upper([]) == ""


# 练习 1.2：match-case 实现 http_status
def http_status(code: int) -> str:
    match code:
        case 200: return "OK"
        case 404: return "Not Found"
        case 500: return "Server Error"
        case _:   return "Unknown"          # _ 通配

assert http_status(200) == "OK"
assert http_status(404) == "Not Found"
assert http_status(500) == "Server Error"
assert http_status(302) == "Unknown"


# 练习 1.3：bool 是 int 子类，True == 1，故 1 == True 为真（隐式数值比较）
# if x: 用 truthiness，语义是"非零/非空"，更准确。
x = 1
assert (x == True) is True                  # ⚠️ 容易误判
assert bool(x) is True

print("第 1 章练习答案全部通过")
