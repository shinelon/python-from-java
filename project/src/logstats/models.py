"""数据模型：一条日志 = 一个不可变值对象（第 4 章 dataclass）。"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class LogEntry:
    """一条访问日志记录。frozen=True → 不可变（类似 Java record）。"""

    timestamp: datetime
    method: str
    path: str
    status: int
    duration: float

    @property
    def is_error(self) -> bool:
        """派生属性：状态码 >= 400 视为错误（用 @property 当属性访问）。"""
        return self.status >= 400
