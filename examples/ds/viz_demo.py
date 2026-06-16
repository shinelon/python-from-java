"""数据科学 3 · 可视化演示，生成 PNG 到 docs/ds/assets/。

运行（需 numpy + matplotlib）:
  uv run --with numpy,matplotlib python examples/ds/viz_demo.py

注：图标题用英文，避免中文字体缺失（matplotlib 默认无 CJK 字体，
跨环境运行时中文会显示为方框；中文标题的代码见 docs/ds/03-viz.md）。
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")          # 无显示环境也能保存
import matplotlib.pyplot as plt
import numpy as np

ASSETS = Path(__file__).resolve().parent.parent.parent / "docs" / "ds" / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

x = np.linspace(0, 2 * np.pi, 100)

# 折线
fig, ax = plt.subplots()
ax.plot(x, np.sin(x), label="sin")
ax.plot(x, np.cos(x), label="cos")
ax.legend()
ax.set_title("Trig Functions")
fig.savefig(ASSETS / "line.png", dpi=100, bbox_inches="tight")
plt.close(fig)

# 柱状
fig, ax = plt.subplots()
ax.bar(["north", "south", "east", "west"], [120, 85, 200, 150])
ax.set_title("Sales by Region")
fig.savefig(ASSETS / "bar.png", dpi=100, bbox_inches="tight")
plt.close(fig)

# 散点
xs = np.random.rand(50) * 10
ys = xs * 2 + np.random.randn(50) * 2
fig, ax = plt.subplots()
ax.scatter(xs, ys)
ax.set_title("Scatter")
fig.savefig(ASSETS / "scatter.png", dpi=100, bbox_inches="tight")
plt.close(fig)

# 子图
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(x, np.sin(x))
axes[0].set_title("sin")
axes[1].plot(x, np.cos(x))
axes[1].set_title("cos")
fig.tight_layout()
fig.savefig(ASSETS / "subplots.png", dpi=100, bbox_inches="tight")
plt.close(fig)

print(f"已生成 4 张图到 {ASSETS}")
