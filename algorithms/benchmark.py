"""Uchala masala bo'yicha rekursiv va iterativ tezlikni solishtirish."""

import time

from .factorial import factorial_iterative, factorial_recursive
from .fibonacci import fib_iterative, fib_recursive_with_count
from .hanoi import hanoi_iterative, hanoi_recursive


def vaqt_olchash(funksiya, arg, takror=1):
    """Funksiyani berilgan argument bilan ishlatib, o'rtacha vaqtni ms da qaytaradi."""
    boshi = time.perf_counter()
    natija = None
    for _ in range(takror):
        natija = funksiya(arg)
    otgan_ms = ((time.perf_counter() - boshi) / takror) * 1000
    return natija, round(otgan_ms, 4)


def run_benchmarks():
    """Faktorial, Fibonachchi va Xanoy uchun taqqoslash jadvalini tayyorlaydi."""
    faktorial_jadval = []
    for n in (5, 10, 20, 50, 100, 250):
        _, rek_ms = vaqt_olchash(factorial_recursive, n, takror=200)
        _, iter_ms = vaqt_olchash(factorial_iterative, n, takror=200)
        faktorial_jadval.append({
            "n": n,
            "recursive_ms": rek_ms,
            "iterative_ms": iter_ms,
            "recursive_calls": n + 1,
            "iterative_steps": max(1, n - 1),
        })

    fib_jadval = []
    for n in (5, 10, 15, 20, 25, 30, 33):
        takror = 20 if n <= 20 else 1
        (qiymat, chaqiruvlar), rek_ms = vaqt_olchash(fib_recursive_with_count, n, takror=takror)
        _, iter_ms = vaqt_olchash(fib_iterative, n, takror=500)
        fib_jadval.append({
            "n": n,
            "value": qiymat,
            "recursive_ms": rek_ms,
            "iterative_ms": iter_ms,
            "recursive_calls": chaqiruvlar,
            "iterative_steps": max(1, n - 1),
        })

    xanoy_jadval = []
    for n in (3, 5, 8, 10, 12, 14):
        takror = 20 if n <= 10 else 3
        rek_qadamlar, rek_ms = vaqt_olchash(hanoi_recursive, n, takror=takror)
        iter_qadamlar, iter_ms = vaqt_olchash(hanoi_iterative, n, takror=takror)
        xanoy_jadval.append({
            "n": n,
            "moves": len(rek_qadamlar),
            "iter_moves": len(iter_qadamlar),
            "recursive_ms": rek_ms,
            "iterative_ms": iter_ms,
        })

    return {
        "factorial": faktorial_jadval,
        "fibonacci": fib_jadval,
        "hanoi": xanoy_jadval,
    }
