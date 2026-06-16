"""异步 2 章 · 同步原语演示（纯标准库）。

运行: python examples/async/02_sync_primitives.py
Semaphore 限流 + Queue 生产者-消费者。
"""
import asyncio


async def limited(sem: asyncio.Semaphore, i: int) -> None:
    async with sem:
        print(f"  start {i}")
        await asyncio.sleep(0.3)
        print(f"  end {i}")


async def producer(queue: asyncio.Queue) -> None:
    for i in range(5):
        await queue.put(i)
    await queue.put(None)      # 哨兵：通知消费者结束


async def consumer(queue: asyncio.Queue) -> None:
    while True:
        item = await queue.get()
        if item is None:
            break
        print(f"  consumed {item}")


async def main() -> None:
    print("== Semaphore 限流（最多 2 并发）==")
    sem = asyncio.Semaphore(2)
    await asyncio.gather(*(limited(sem, i) for i in range(5)))

    print("== Queue 生产者-消费者 ==")
    q: asyncio.Queue = asyncio.Queue()
    await asyncio.gather(producer(q), consumer(q))


if __name__ == "__main__":
    asyncio.run(main())
