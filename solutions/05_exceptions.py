"""第 5 章 练习参考答案 —— python solutions/05_exceptions.py 通过（纯标准库）。"""


# 练习 5.1：EAFP（直接尝试，避免 exists/open 竞态）
def read_or_none(path) -> str | None:
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None

assert read_or_none("nonexistent_file.txt") is None


# 练习 5.2：异常层次 + 异常链
class AppError(Exception): ...
class ValidationError(AppError): ...

def parse_age(s: str) -> int:
    try:
        age = int(s)
    except ValueError as e:
        raise ValidationError(f"not an integer: {s!r}") from e
    if age < 0:
        raise ValidationError(f"age can't be negative: {age}")
    return age

assert parse_age("30") == 30
try:
    parse_age("abc")
    raise AssertionError("should raise")
except ValidationError as e:
    assert e.__cause__ is not None          # 异常链保留
try:
    parse_age("-5")
    raise AssertionError("should raise")
except ValidationError:
    pass


# 练习 5.3：except: 捕获 BaseException（含 KeyboardInterrupt/SystemExit），
#           except Exception: 只捕普通异常，更安全。
assert issubclass(KeyboardInterrupt, BaseException)
assert not issubclass(KeyboardInterrupt, Exception)

print("第 5 章练习答案全部通过")
