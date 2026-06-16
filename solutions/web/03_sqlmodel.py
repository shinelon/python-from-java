"""进阶 3 练习参考答案 —— SQLModel 可运行 demo。

主项目 bookmarks-api 用 SQLAlchemy 2.0，这里补一个 SQLModel 可运行版（练习 3.1）。
需 sqlmodel（bookmarks-api 环境已含）。
"""
from sqlmodel import Field, Session, SQLModel, create_engine, select


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str


class Bookmark(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    url: str
    title: str
    user_id: int = Field(foreign_key="user.id")


engine = create_engine("sqlite://")          # 内存库（同步）
SQLModel.metadata.create_all(engine)

with Session(engine) as session:
    alice = User(username="alice")
    session.add(alice)
    session.commit()
    session.refresh(alice)

    session.add(Bookmark(url="https://x.com", title="X", user_id=alice.id))
    session.commit()

    bms = session.exec(select(Bookmark).where(Bookmark.user_id == alice.id)).all()
    assert len(bms) == 1
    assert bms[0].title == "X"

print("进阶 3 章练习答案（SQLModel demo）通过")
