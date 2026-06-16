"""数据科学 2 · Pandas 演示。

运行（需 pandas）: uv run --with pandas python examples/ds/pandas_demo.py
"""
import pandas as pd

df = pd.DataFrame({
    "region": ["north", "north", "south", "south", "east"],
    "product": ["A", "B", "A", "B", "A"],
    "amount": [100, 150, 80, 120, 200],
})

print("== 原始 ==")
print(df)

print("\n== 筛选 amount > 100 ==")
print(df[df["amount"] > 100])

print("\n== groupby region 求和 ==")
print(df.groupby("region")["amount"].sum())

print("\n== 多聚合 sum/mean/count ==")
print(df.groupby("region")["amount"].agg(["sum", "mean", "count"]))
