"""FastAPI 应用与路由（第 2、3 章贯穿）。"""
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from bookmarks_api.config import settings
from bookmarks_api.db import get_db, init_db
from bookmarks_api.deps import get_current_user
from bookmarks_api.models import Bookmark, User
from bookmarks_api.schemas import BookmarkCreate, BookmarkOut, UserCreate, UserOut
from bookmarks_api.security import generate_api_key


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()    # 启动时建表
    yield


app = FastAPI(title="Bookmarks API", version="0.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/users", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserCreate, db: AsyncSession = Depends(get_db)) -> User:
    existing = await db.execute(select(User).where(User.username == payload.username))
    if existing.scalar_one_or_none():
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "username already taken")
    user = User(username=payload.username, api_key=generate_api_key())
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


@app.get("/bookmarks", response_model=list[BookmarkOut])
async def list_bookmarks(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[Bookmark]:
    result = await db.execute(
        select(Bookmark)
        .where(Bookmark.user_id == user.id)
        .order_by(Bookmark.created_at.desc())
    )
    return list(result.scalars().all())


@app.post("/bookmarks", response_model=BookmarkOut, status_code=status.HTTP_201_CREATED)
async def create_bookmark(
    payload: BookmarkCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Bookmark:
    bookmark = Bookmark(url=str(payload.url), title=payload.title, user_id=user.id)
    db.add(bookmark)
    await db.commit()
    await db.refresh(bookmark)
    return bookmark


@app.get("/bookmarks/{bookmark_id}", response_model=BookmarkOut)
async def get_bookmark(
    bookmark_id: int,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Bookmark:
    bookmark = await _get_owned(bookmark_id, user, db)
    if bookmark is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "bookmark not found")
    return bookmark


@app.delete("/bookmarks/{bookmark_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_bookmark(
    bookmark_id: int,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> None:
    bookmark = await _get_owned(bookmark_id, user, db)
    if bookmark is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "bookmark not found")
    await db.delete(bookmark)
    await db.commit()


async def _get_owned(bookmark_id: int, user: User, db: AsyncSession) -> Bookmark | None:
    """只返回属于该用户的书签（权限隔离的核心）。"""
    result = await db.execute(
        select(Bookmark).where(Bookmark.id == bookmark_id, Bookmark.user_id == user.id)
    )
    return result.scalar_one_or_none()
