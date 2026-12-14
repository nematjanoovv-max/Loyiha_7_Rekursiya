"""Faktorial hisoblash: rekursiv va iterativ yechimlar hamda qadamlar izi."""

from __future__ import annotations

from typing import Any


def factorial_recursive(n: int) -> int:
    """n! ni rekursiv usulda hisoblaydi."""
    if n < 0:
        raise ValueError("Manfiy son uchun faktorial aniqlanmagan.")
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


def factorial_iterative(n: int) -> int:
    """n! ni iterativ (sikl) usulda hisoblaydi."""
    if n < 0:
        raise ValueError("Manfiy son uchun faktorial aniqlanmagan.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def trace_factorial_recursive(n: int) -> dict[str, Any]:
    """Rekursiv faktorialning stek (Call Stack) bo'yicha qadamlarini qaytaradi."""
    if not 0 <= n <= 12:
        raise ValueError("Vizualizatsiya uchun n 0 dan 12 gacha bo'lishi kerak.")

    steps: list[dict[str, Any]] = []
    stack: list[dict[str, Any]] = []

    def _solve(k: int) -> int:
        frame = {"n": k, "status": "kutmoqda", "result": None}
        stack.append(frame)
        steps.append(
            {
                "action": "call",
                "k": k,
                "line": 1 if k == n else 4,
                "message": f"factorial({k}) chaqirildi va stekka qo'shildi.",
                "stack": [dict(item) for item in stack],
            }
        )

        if k <= 1:
            stack[-1]["status"] = "tayanch"
            stack[-1]["result"] = 1
            steps.append(
                {
                    "action": "base",
                    "k": k,
                    "value": 1,
                    "line": 3,
                    "message": f"Tayanch holat: {k}! = 1. Endi stekdan orqaga qaytamiz.",
                    "stack": [dict(item) for item in stack],
                }
            )
            stack.pop()
            return 1

        sub_val = _solve(k - 1)
        val = k * sub_val
        stack[-1]["status"] = "hisoblandi"
        stack[-1]["result"] = val
        steps.append(
            {
                "action": "return",
                "k": k,
                "value": val,
                "line": 4,
                "message": f"factorial({k}) = {k} * {sub_val} = {val} qaytarildi.",
                "stack": [dict(item) for item in stack],
            }
        )
        stack.pop()
        return val

    result = _solve(n)
    steps.append(
        {
            "action": "done",
            "k": n,
            "value": result,
            "line": 4,
            "message": f"Tayyor! {n}! = {result}. Stek bo'shadi.",
            "stack": [],
        }
    )
    return {
        "n": n,
        "result": result,
        "total_calls": n + 1 if n > 0 else 1,
        "steps": steps,
    }


def trace_factorial_iterative(n: int) -> dict[str, Any]:
    """Iterativ faktorialning sikl qadamlarini qaytaradi."""
    if not 0 <= n <= 12:
        raise ValueError("Vizualizatsiya uchun n 0 dan 12 gacha bo'lishi kerak.")

    result = 1
    steps: list[dict[str, Any]] = [
        {
            "step": 0,
            "i": None,
            "result": 1,
            "line": 2,
            "message": "Boshlang'ich qiymat: natija = 1",
        }
    ]
    for i in range(2, n + 1):
        prev = result
        result *= i
        steps.append(
            {
                "step": i - 1,
                "i": i,
                "prev": prev,
                "result": result,
                "line": 4,
                "message": f"i = {i}: natija = {prev} * {i} = {result}",
            }
        )

    return {
        "n": n,
        "result": result,
        "iterations": max(0, n - 1),
        "steps": steps,
    }
