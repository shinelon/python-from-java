"""测试夹具：内存 SQLite + 覆盖 get_db 依赖（第 4 章）。"""
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from bookmarks_api.db import Base, get_db
from bookmarks_api.main import app


@pytest_asyncio.fixture
async def client():
    """每个测试用独立的内存数据库 + httpx AsyncClient（不打端口）。"""
    engine = create_async_engine(
        "sqlite+aiosqlite://",                 # 内存 SQLite
        poolclass=StaticPool,                  # 共享单连接，保证内存库一致
        connect_args={"check_same_thread": False},
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    TestSession = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async def override_get_db():
        async with TestSession() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()
    await engine.dispose()
