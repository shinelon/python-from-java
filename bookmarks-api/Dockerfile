# 多阶段构建 bookmarks-api（详细说明见 docs/eng/04-package-deploy.md）
# 需 Docker 环境：docker build -t bookmarks-api . && docker run -p 8000:8000 bookmarks-api

# ---- 阶段 1：builder，装依赖（变化少，缓存命中率高）----
FROM python:3.13-slim AS builder
RUN pip install uv
WORKDIR /app
COPY pyproject.toml ./
# 先装依赖、不装项目本身（这层缓存命中率高；--no-dev 排除测试依赖）
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --no-dev --no-install-project
COPY src/ ./src/
# 再装项目本身
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --no-dev

# ---- 阶段 2：runtime，小镜像 ----
FROM python:3.13-slim
WORKDIR /app
COPY --from=builder /app/.venv /app/.venv
COPY src/ ./src/
ENV PATH="/app/.venv/bin:$PATH"
EXPOSE 8000
CMD ["uvicorn", "bookmarks_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
