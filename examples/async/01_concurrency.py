"""异步 1/2 章 · 并发计时演示（纯标准库）。

运行: python examples/async/01_concurrency.py
对比串行 vs 并发（create_task）的耗时。
"""
import asyncio
import time


async def fetch(name: str, seconds: float) -> str:
    await asyncio.sleep(seconds)
    return f"{name}:{seconds}s"


async def serial() -> float:
    """串行：总耗时 ≈ 各任务之和。"""
    t0 = time.perf_counter()
    await fetch("a", 0.3)
    await fetch("b", 0.2)
    await fetch("c", 0.4)
    return time.perf_counter() - t0


async def concurrent() -> float:
    """并发（create_task + gather）：总耗时 ≈ 最长任务。"""
    t0 = time.perf_counter()
    tasks = [
        asyncio.create_task(fetch("a", 0.3)),
        asyncio.create_task(fetch("b", 0.2)),
        asyncio.create_task(fetch("c", 0.4)),
    ]
    await asyncio.gather(*tasks)
    return time.perf_counter() - t0


async def main() -> None:
    print(f"串行: {await serial():.2f}s   (约 0.9s)")
    print(f"并发: {await concurrent():.2f}s   (约 0.4s)")


if __name__ == "__main__":
    asyncio.run(main())
