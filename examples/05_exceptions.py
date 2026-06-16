"""第 5 章 · 异常 —— 可运行示例。

运行:  python examples/05_exceptions.py
重点:  try/except/else/finally、EAFP、异常链、自定义异常层次。
注意:  Python 没有 checked exceptions，全是 unchecked。
"""
import json

# 1) 完整结构：try / except / else / finally
def safe_int(s: str) -> int:
    try:
        n = int(s)                  # 可能抛 ValueError
    except ValueError:
        print(f"  [!] 不是整数: {s!r}")
        return 0
    else:
        return n + 100              # ✅ 没异常才走（与 except 分离）
    finally:
        print("  (finally 总会执行)")
print("safe_int('42'):", safe_int("42"))
print("safe_int('x'):", safe_int("x"))

# 2) EAFP vs LBYL：先做错了再说 vs 先检查再做
# LBYL (Java 习惯)
d = {"a": 1}
val = d["a"] if "a" in d else None
# EAFP (Python 习惯) —— 避免检查/使用间的竞态
try:
    val = d["a"]
except KeyError:
    val = None
print("EAFP val:", val)

# 3) 异常链：raise ... from 保留原始原因
def load_config(raw: str):
    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError("invalid config") from e   # __cause__ 链上
try:
    load_config("{bad json")
except ValueError as e:
    print("捕获:", e, "| 原因:", e.__cause__)

# 4) 自定义异常层次（便于按粒度捕获）
class AppError(Exception): ...
class ValidationError(AppError): ...

def parse_age(s: str) -> int:
    try:
        age = int(s)
    except ValueError as e:
        raise ValidationError(f"not int: {s!r}") from e
    if age < 0:
        raise ValidationError(f"negative: {age}")
    return age

for s in ["30", "abc", "-5"]:
    try:
        print(f"parse_age({s!r}) =", parse_age(s))
    except ValidationError as e:
        print(f"parse_age({s!r}) 失败:", e)

# 5) 裸 except 危险：连 Ctrl+C 都吞，永远别用
# ❌  except:
# ✅  except Exception:
