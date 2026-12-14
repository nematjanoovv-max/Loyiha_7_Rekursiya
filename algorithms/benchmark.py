"""Rekursiv va iterativ yechimlarning ishlash vaqti hamda qadamlarini o'lchash."""

from __future__ import annotations

import time
from typing import Any, Callable

from .factorial import factorial_iterative, factorial_recursive
from .fibonacci import fib_iterative, fib_recursive_with_count
from .hanoi import hanoi_iterative, hanoi_recursive


def _measure_ms(fn: Callable[[], Any], repeats: int = 1) -> tuple[Any, float]:
    start = time.perf_counter()
    res = None
    for _ in range(repeats):
        res = fn()
    elapsed_ms = ((time.perf_counter() - start) / repeats) * 1000.0
    return res, round(elapsed_ms, 4)


def run_benchmarks() -> dict[str, Any]:
    """Uchala masala bo'yicha rekursiv va iterativ tezlikni solishtiradi."""
    factorial_rows: list[dict[str, Any]] = []
    for n in (5, 10, 20, 50, 100, 250):
        _, rec_ms = _measure_ms(lambda n=n: factorial_recursive(n), repeats=200)
        _, iter_ms = _measure_ms(lambda n=n: factorial_iterative(n), repeats=200)
        factorial_rows.append(
            {
                "n": n,
                "recursive_ms": rec_ms,
                "iterative_ms": iter_ms,
                "recursive_calls": n + 1,
                "iterative_steps": max(1, n - 1),
            }
        )

    fibonacci_rows: list[dict[str, Any]] = []
    for n in (5, 10, 15, 20, 25, 30, 33):
        repeats = 20 if n <= 20 else 1
        (val, rec_calls), rec_ms = _measure_ms(
            lambda n=n: fib_recursive_with_count(n), repeats=repeats
        )
        _, iter_ms = _measure_ms(lambda n=n: fib_iterative(n), repeats=500)
        fibonacci_rows.append(
            {
                "n": n,
                "value": val,
                "recursive_ms": rec_ms,
                "iterative_ms": iter_ms,
                "recursive_calls": rec_calls,
                "iterative_steps": max(1, n - 1),
            }
        )

    hanoi_rows: list[dict[str, Any]] = []
    for n in (3, 5, 8, 10, 12, 14):
        repeats = 20 if n <= 10 else 3
        rec_moves, rec_ms = _measure_ms(lambda n=n: hanoi_recursive(n), repeats=repeats)
        iter_moves, iter_ms = _measure_ms(lambda n=n: hanoi_iterative(n), repeats=repeats)
        hanoi_rows.append(
            {
                "n": n,
                "moves": len(rec_moves),
                "iter_moves": len(iter_moves),
                "recursive_ms": rec_ms,
                "iterative_ms": iter_ms,
            }
        )

    return {
        "factorial": factorial_rows,
        "fibonacci": fibonacci_rows,
        "hanoi": hanoi_rows,
    }
