# bookmarks-api — 进阶篇贯穿项目

《Python for Java Developers》进阶篇（Web 后端）的贯穿项目：一个**书签/链接收藏 REST API**，串起 pydantic、FastAPI、SQLAlchemy 2.0 async、API Key 认证、pytest 测试。

## 快速开始

```bash
cd bookmarks-api
uv sync                         # 安装依赖（含 dev）
uv run python -m bookmarks_api.seed   # 建表 + 种子用户 alice
uv run uvicorn bookmarks_api.main:app --reload   # 启动，访问 http://127.0.0.1:8000
```

打开自动文档：<http://127.0.0.1:8000/docs>（Swagger UI）。

## 测试

```bash
uv run pytest -v
```

## API 概览

| 方法 | 路径 | 认证 | 说明 |
|---|---|---|---|
| GET | `/health` | 无 | 健康检查 |
| POST | `/users` | 无 | 注册用户，返回 api_key |
| GET | `/bookmarks` | ✅ | 列出当前用户的书签 |
| POST | `/bookmarks` | ✅ | 新建书签 |
| GET | `/bookmarks/{id}` | ✅ | 获取书签（仅自己的） |
| DELETE | `/bookmarks/{id}` | ✅ | 删除书签（仅自己的） |

认证：请求头带 `X-API-Key: <注册时返回的 key>`。

```bash
# 示例
curl -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" \
  -d '{"username":"alice"}'
# → {"id":1,"username":"alice","api_key":"bm_...","created_at":"..."}

curl http://127.0.0.1:8000/bookmarks -H "X-API-Key: bm_..."
```

## 结构

```
bookmarks-api/
├── pyproject.toml
├── .env.example
├── src/bookmarks_api/
│   ├── config.py     # pydantic-settings 配置
│   ├── db.py         # SQLAlchemy async engine/session
│   ├── models.py     # ORM 模型（User, Bookmark）
│   ├── schemas.py    # pydantic API 契约
│   ├── security.py   # API Key 生成
│   ├── deps.py       # 依赖注入：X-API-Key → current_user
│   ├── main.py       # FastAPI app + 路由
│   └── seed.py       # 种子数据
└── tests/
    ├── conftest.py   # 内存 DB + AsyncClient 夹具
    └── test_api.py
```
