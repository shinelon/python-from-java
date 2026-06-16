"""第 3 章 练习参考答案 —— python solutions/03_data_model.py 通过。"""

# 练习 3.1：预测输出（用 assert 验证）
a = [1, 2, 3]
b = a                # 同一对象
c = a.copy()         # 浅拷贝
b.append(4)
c.append(5)
assert a == [1, 2, 3, 4]
assert b == [1, 2, 3, 4]
assert c == [1, 2, 3, 5]
assert (a == b) is True and (a is b) is True
assert (a == c) is False and (a is c) is False


# 练习 3.2：判断正确性
# (a) if name == None → ❌ 应用 is None
# (b) if items is not None and len(items) > 0 → 啰嗦
# (c) if items: → ✅ Pythonic（truthiness）
items = [1]
assert bool(items) is True
assert bool([]) is False
# (d) a == b 比较列表内容 → ✅ 正确
assert [1, 2] == [1, 2]


# 练习 3.3：深拷贝二维矩阵（不用 deepcopy）
def deep_copy_matrix(m: list[list[float]]) -> list[list[float]]:
    return [row.copy() for row in m]      # 元素是不可变标量时，逐行浅拷贝足够

orig = [[1, 2], [3, 4]]
copy_ = deep_copy_matrix(orig)
copy_[0].append(99)
assert orig == [[1, 2], [3, 4]]           # 原矩阵不受影响

print("第 3 章练习答案全部通过")
