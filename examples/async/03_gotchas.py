"""异步 3 章 · 阻塞陷阱与 to_thread（纯标准库）。

运行: python examples/async/03_gotchas.py
演示：to_thread 把同步阻塞托管到线程，事件循环（心跳）持续运行。
"""
import asyncio
import time


def blocking_io(seconds: float) -> float:
    time.sleep(seconds)        # 同步阻塞（若直接放在 async def 里会卡死循环）
    return seconds


async def good() -> None:
    """✅ to_thread 托管阻塞调用，循环不被卡。"""
    print("  good: 托管阻塞到线程 1s")
    await asyncio.to_thread(blocking_io, 1.0)
    print("  good: 结束")


async def heartbeat() -> None:
    for _ in range(10):
        print("  - heartbeat")
        await asyncio.sleep(0.1)


async def main() -> None:
    print("== 演示 good：to_thread 期间心跳持续（循环未被阻塞）==")
    await asyncio.gather(good(), heartbeat())


if __name__ == "__main__":
    asyncio.run(main())
