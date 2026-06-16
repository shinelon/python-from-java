"""API 契约：pydantic 模型（请求体 / 响应体）。与 ORM models 分离（第 1、3 章）。"""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)   # 允许从 ORM 对象读取
    id: int
    username: str
    api_key: str
    created_at: datetime


class BookmarkCreate(BaseModel):
    url: HttpUrl
    title: str = Field(min_length=1, max_length=200)


class BookmarkOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    url: str
    title: str
    created_at: datetime
