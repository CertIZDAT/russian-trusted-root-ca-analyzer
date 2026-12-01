from __future__ import annotations

import multiprocessing as mp
from multiprocessing.pool import AsyncResult
from typing import Callable, TypeVar

_T = TypeVar("_T")


def process_batch(
    target_func: Callable[[str, int, list[str], int, int, int], _T],
    batch: list[str],
    batch_idx: int,
    total_batch: int,
    timeout: int,
) -> list[AsyncResult[_T]]:
    results: list[AsyncResult[_T]] = []
    THREAD_MULTIPLIER: int = 8
    with mp.Pool(mp.cpu_count() * THREAD_MULTIPLIER) as pool:
        for i, link in enumerate(batch):
            results.append(
                pool.apply_async(
                    target_func, (link, i + 1, batch, batch_idx, total_batch, timeout)
                )
            )
        pool.close()
        pool.join()
    return results
