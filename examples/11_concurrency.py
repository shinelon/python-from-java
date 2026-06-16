"""第 11 章 · 并发模型 —— 可运行示例（用真实计时揭示 GIL）。

运行:  python examples/11_concurrency.py
重点:  CPU 密集——多线程受 GIL 不加速，多进程才真并行。
       IO 密集——多线程/asyncio 有效（等待时释放 GIL）。

注意:  Windows 用 spawn 启动子进程，多进程代码必须放在
       `if __name__ == "__main__":` 守卫内（见文件末尾）。
"""
import asyncio
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from threading import Thread

# CPU 任务：模块级函数（spawn 的子进程需要能 import 它）
N = 3_000_000


def cpu_heavy(n: int) -> int:
    """纯 CPU 计算（求平方和）。"""
    return sum(i * i for i in range(n))


def time_it(label: str, fn) -> None:
    start = time.perf_counter()
    fn()
    print(f"  {label:28s} {time.perf_counter() - start:6.2f}s")


def main() -> None:
    print("== CPU 密集：4 次独立计算 ==")

    def serial_cpu():
        for _ in range(4):
            cpu_heavy(N)
    time_it("串行 (单线程)", serial_cpu)

    def threads_cpu():
        ts = [Thread(target=cpu_heavy, args=(N,)) for _ in range(4)]
        for t in ts: t.start()
        for t in ts: t.join()
    time_it("多线程 (受 GIL)", threads_cpu)        # ≈ 串行，甚至更慢

    def procs_cpu():
        with ProcessPoolExecutor(max_workers=4) as ex:
            list(ex.map(cpu_heavy, [N] * 4))
    time_it("多进程 (真并行)", procs_cpu)           # 明显更快

    print("\n== IO 密集：4 次 sleep(0.5) ==")

    def serial_io():
        for _ in range(4):
            time.sleep(0.5)
    time_it("串行 IO", serial_io)                   # ≈ 2s

    def threads_io():
        with ThreadPoolExecutor(max_workers=4) as ex:
            list(ex.map(lambda _: time.sleep(0.5), range(4)))
    time_it("多线程 IO", threads_io)                # ≈ 0.5s（等待时释放 GIL）

    async def async_io():
        await asyncio.gather(*(asyncio.sleep(0.5) for _ in range(4)))
    time_it("asyncio", lambda: asyncio.run(async_io()))  # ≈ 0.5s

    print("\n结论：CPU 并行用多进程；IO 并发用多线程或 asyncio。")


# Windows/macOS 的 spawn 启动方式要求：启动子进程的代码必须在此守卫内，
# 否则子进程会重新 import 本模块并递归启动进程。Linux 默认 fork 不受影响。
if __name__ == "__main__":
    main()
