"""依赖注入：X-API-Key → current_user（第 2、3 章，FastAPI 的灵魂）。"""
from fastapi import Depends, Header, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from bookmarks_api.db import get_db
from bookmarks_api.models import User


async def get_current_user(
    x_api_key: str | None = Header(None, alias="X-API-Key"),
    db: AsyncSession = Depends(get_db),
) -> User:
    """从请求头解析 API key，返回对应用户；无效则 401。"""
    if not x_api_key:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "missing api key")
    result = await db.execute(select(User).where(User.api_key == x_api_key))
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "invalid api key")
    return user
