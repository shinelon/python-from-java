"""进阶 1 练习参考答案（可运行）。需 pydantic + pydantic-settings。

运行：在 bookmarks-api 环境下  uv run python solutions/web/01_pydantic.py
（或复制到任意装了 pydantic 的环境）
"""
import os
import re

from pydantic import BaseModel, Field, ValidationError, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


# 练习 1.1：User 模型（email 用正则校验避免 pydantic[email] 依赖；age 18-120）
class User(BaseModel):
    email: str
    age: int = Field(ge=18, le=120)
    role: str = "user"

    @field_validator("email")
    @classmethod
    def valid_email(cls, v: str) -> str:
        if not re.match(r"^[\w.+-]+@[\w-]+\.[\w.-]+$", v):
            raise ValueError("invalid email")
        return v


try:
    User(email="a@b.com", age=5)
    raise AssertionError("should fail")
except ValidationError:
    print("练习 1.1: age=5 被正确拒绝（ValidationError）")


# 练习 1.2：username 自动小写去空格
class Signup(BaseModel):
    username: str

    @field_validator("username")
    @classmethod
    def normalize(cls, v: str) -> str:
        return v.strip().lower()


assert Signup(username="  Alice  ").username == "alice"
print("练习 1.2: username 规范化为 'alice'")


# 练习 1.3：Settings 环境变量（自动类型转换）
class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore")
    port: int = 8000
    debug: bool = False


os.environ["PORT"] = "9000"
os.environ["DEBUG"] = "true"
s = Settings()
assert s.port == 9000 and s.debug is True
print(f"练习 1.3: PORT={s.port} DEBUG={s.debug}（字符串自动转 int/bool）")

print("进阶 1 章练习答案全部通过")
