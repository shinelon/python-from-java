# 进阶篇练习参考答案

进阶篇（Web 后端）的练习答案大多**内嵌在各章正文的折叠"参考答案"**中。这里补充两个**需要独立运行环境**的可运行版本：

- `01_pydantic.py` — pydantic-settings 环境变量配置（练习 1.3）+ 校验器（1.1 / 1.2）
- `03_sqlmodel.py` — SQLModel demo（练习 3.1；主项目用 SQLAlchemy，这里补 SQLModel 可运行版）

运行（需 `pydantic` / `sqlmodel`，`bookmarks-api` 环境已含）：

```bash
cd bookmarks-api
uv run python ../solutions/web/01_pydantic.py
uv run python ../solutions/web/03_sqlmodel.py
```

> 贯穿项目 `bookmarks-api/` 本身就是进阶篇的完整可运行范例（含 10 个 pytest 测试，`uv run pytest`）。
