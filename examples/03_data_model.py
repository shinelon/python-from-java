"""第 3 章 · 数据模型 —— 可运行示例（== vs is 是重灾区）。

运行:  python examples/03_data_model.py
重点:  == 与 is 的镜像关系、引用语义、浅/深拷贝。
"""
import copy

# 1) ⚠️ == vs is —— 和 Java 正好镜像
#    Java: == 比引用, .equals() 比值
#    Python: == 比值, is 比身份(同一对象)
print("== 比值:", [1, 2] == [1, 2])       # True
print("is 比身份:", [1, 2] is [1, 2])     # False (两个不同对象)
print("判 None 用 is:", (None is None))   # True

# 2) 小整数缓存 (-5 ~ 256)，is 可能意外为真——别依赖
a, b = 256, 256
print("256 is 256:", a is b)              # True (缓存)
a, b = 257, 257
print("257 is 257:", a is b)              # CPython 下通常 True(编译期常量),
                                          # 但跨不同运行时来源不保证——规则:别依赖

# 3) 引用语义：b = a 不是拷贝
xs = [1, 2, 3]
ys = xs                                   # 同一对象
ys.append(4)
print("xs 也变了:", xs)                   # [1, 2, 3, 4]

# 4) 浅拷贝 vs 深拷贝
matrix = [[1, 2], [3, 4]]
shallow = matrix.copy()                   # 外层新，内层共享
shallow[0].append(99)
print("浅拷贝波及内层:", matrix)          # [[1, 2, 99], [3, 4]]

matrix = [[1, 2], [3, 4]]
deep = copy.deepcopy(matrix)              # 递归复制
deep[0].append(99)
print("深拷贝互不影响:", matrix)          # [[1, 2], [3, 4]]

# 5) tuple 装可变对象：不可变仅指引用不变
t = ([1, 2],)
t[0].append(3)                            # ✅ 合法
print("tuple 内 list 可变:", t)           # ([1, 2, 3],)

# 6) hashable：可变对象不能做 dict key
d = {}
d[("x", 1)] = "ok"                        # tuple 可哈希
try:
    d[["x", 1]] = "no"                    # list 不可哈希
except TypeError as e:
    print("list 不能做 key:", e)
