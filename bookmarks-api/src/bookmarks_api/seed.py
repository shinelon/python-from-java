"""种子数据脚本：python -m bookmarks_api.seed"""
import asyncio

from sqlalchemy import select

from bookmarks_api.db import async_session, init_db
from bookmarks_api.models import Bookmark, User
from bookmarks_api.security import generate_api_key


async def main() -> None:
    await init_db()
    async with async_session() as db:
        exists = await db.execute(select(User).where(User.username == "alice"))
        if exists.scalar_one_or_none() is None:
            alice = User(username="alice", api_key="bm_alice_demo_key")
            alice.bookmarks = [
                Bookmark(url="https://fastapi.tiangolo.com", title="FastAPI"),
                Bookmark(url="https://docs.pydantic.dev", title="pydantic"),
            ]
            db.add(alice)
            await db.commit()
            print("seeded: alice, api_key=bm_alice_demo_key")
        else:
            print("already seeded")


if __name__ == "__main__":
    asyncio.run(main())
