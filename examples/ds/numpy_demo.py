"""数据科学 1 · NumPy 演示。

运行（需 numpy）: uv run --with numpy python examples/ds/numpy_demo.py
"""
import time

import numpy as np

# 1) 向量化 vs Python 循环
n = 1_000_000
a_list, b_list = list(range(n)), list(range(n))
t = time.perf_counter()
sum(x + y for x, y in zip(a_list, b_list))
loop_ms = (time.perf_counter() - t) * 1000

a, b = np.arange(n), np.arange(n)
t = time.perf_counter()
(a + b).sum()
vec_ms = (time.perf_counter() - t) * 1000
print(f"循环:   {loop_ms:.1f}ms")
print(f"向量化: {vec_ms:.1f}ms  (快约 {loop_ms / vec_ms:.0f} 倍)")

# 2) 广播
m = np.array([[1, 2, 3], [4, 5, 6]])
print("广播 (2x3) + (3,):", (m + np.array([10, 20, 30])).tolist())

# 3) 布尔索引
arr = np.array([5, 12, 8, 3, 17])
print("布尔索引 (>10):", arr[arr > 10].tolist())

# 4) 线性代数
A = np.array([[1, 2], [3, 4]])
print("A @ A =\n", A @ A)
