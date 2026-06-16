"""第 11 章 练习参考答案 —— python solutions/11_concurrency.py 通过。

注：11.1 为演示题（计时与机器相关，不做严格 assert），其余用 assert。
"""
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor
from threading import Thread


# 练习 11.1：演示 CPU 多线程受 GIL，不比串行快
def heavy(n: int) -> int:
    return sum(i * i for i in range(n))

N = 2_000_000
t0 = time.perf_counter()
for _ in range(3):
    heavy(N)
serial = time.perf_counter() - t0

t0 = time.perf_counter()
ts = [Thread(target=heavy, args=(N,)) for _ in range(3)]
for t in ts: t.start()
for t in ts: t.join()
threaded = time.perf_counter() - t0
print(f"  11.1  serial={serial:.2f}s  threaded={threaded:.2f}s  (GIL: 多线程不加速 CPU)")


# 练习 11.2：ThreadPoolExecutor 并发（IO：用本地 sleep 模拟）
def work(i: int) -> int:
    time.sleep(0.2)
    return i

t0 = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(work, range(4)))
elapsed = time.perf_counter() - t0
assert results == [0, 1, 2, 3]
assert elapsed < 0.6                        # 并发，远小于 4×0.2


# 练习 11.3：asyncio 并发 sleep，总耗时≈最长那个
async def task(i: int, s: float) -> int:
    await asyncio.sleep(s)
    return i

async def main():
    return await asyncio.gather(task(1, 0.2), task(2, 0.3), task(3, 0.15))

t0 = time.perf_counter()
res = asyncio.run(main())
elapsed = time.perf_counter() - t0
assert res == [1, 2, 3]
assert elapsed < 0.45                       # ≈0.3s（最长任务）

print("第 11 章练习答案全部通过")
