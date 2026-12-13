"""Benchmark linear search (list), binary_search, and hash lookup (set)."""

import random
import time

from algorithms import binary_search


def run_benchmark():
    """Time 500 random lookups across list, binary_search, and set for four sizes."""
    sizes = [1_000, 10_000, 100_000, 1_000_000]
    lookups = 500
    random.seed(42)

    print(f"{'n':>10} | {'x in list (s)':>14} | {'binary_search (s)':>17} | {'x in set (s)':>13}")
    print("-" * 63)

    for n in sizes:
        items = list(range(n))
        item_set = set(items)
        targets = [random.randrange(n) for _ in range(lookups)]

        start = time.perf_counter()
        for target in targets:
            _ = target in items
        list_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            _ = binary_search(items, target)
        bs_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            _ = target in item_set
        set_time = time.perf_counter() - start

        print(f"{n:>10,} | {list_time:>14.6f} | {bs_time:>17.6f} | {set_time:>13.6f}")


if __name__ == "__main__":
    run_benchmark()
