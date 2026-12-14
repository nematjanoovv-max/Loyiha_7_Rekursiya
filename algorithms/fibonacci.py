"""Fibonachchi sonlari: rekursiv, iterativ yechimlar va chaqiruvlar daraxti."""

from __future__ import annotations

from collections import Counter
from typing import Any


def fib_recursive(n: int) -> int:
    """n-chi Fibonachchi sonini oddiy rekursiya bilan topadi."""
    if n < 0:
        raise ValueError("Manfiy indeks uchun Fibonachchi aniqlanmagan.")
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_recursive_with_count(n: int) -> tuple[int, int]:
    """n-chi Fibonachchi soni va jami funksiya chaqiruvlari sonini qaytaradi."""
    if n < 0:
        raise ValueError("Manfiy indeks uchun Fibonachchi aniqlanmagan.")
    calls = 0

    def _fib(k: int) -> int:
        nonlocal calls
        calls += 1
        if k <= 1:
            return k
        return _fib(k - 1) + _fib(k - 2)

    return _fib(n), calls


def fib_iterative(n: int) -> int:
    """n-chi Fibonachchi sonini iterativ (sikl) usulda topadi."""
    if n < 0:
        raise ValueError("Manfiy indeks uchun Fibonachchi aniqlanmagan.")
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def trace_fib_tree(n: int) -> dict[str, Any]:
    """Rekursiv Fibonachchi chaqiruvlar daraxtini va takrorlanish statistikasini tuzadi."""
    if not 0 <= n <= 8:
        raise ValueError("Daraxtni chizish uchun n 0 dan 8 gacha bo'lishi kerak.")

    nodes: list[dict[str, Any]] = []
    counts: Counter[int] = Counter()
    next_id = 0

    def _build(k: int, parent_id: int | None, depth: int) -> int:
        nonlocal next_id
        node_id = next_id
        next_id += 1
        counts[k] += 1

        node: dict[str, Any] = {
            "id": node_id,
            "k": k,
            "parent_id": parent_id,
            "depth": depth,
            "children": [],
            "value": None,
            "line": 3 if k <= 1 else 4,
        }
        nodes.append(node)

        if k <= 1:
            node["value"] = k
            return node_id

        left_id = _build(k - 1, node_id, depth + 1)
        right_id = _build(k - 2, node_id, depth + 1)
        node["children"] = [left_id, right_id]
        node["value"] = nodes[left_id]["value"] + nodes[right_id]["value"]
        return node_id

    root_id = _build(n, None, 0)
    for node in nodes:
        node["repeat_total"] = counts[node["k"]]

    repeated_summary = [
        {"k": k, "count": count}
        for k, count in sorted(counts.items(), reverse=True)
        if count > 1
    ]

    return {
        "n": n,
        "result": nodes[root_id]["value"],
        "total_calls": len(nodes),
        "nodes": nodes,
        "counts": {str(k): v for k, v in sorted(counts.items(), reverse=True)},
        "repeated_summary": repeated_summary,
    }


def trace_fib_iterative(n: int) -> dict[str, Any]:
    """Iterativ Fibonachchi qadamlarini qaytaradi."""
    if not 0 <= n <= 30:
        raise ValueError("Vizualizatsiya uchun n 0 dan 30 gacha bo'lishi kerak.")

    if n == 0:
        return {
            "n": 0,
            "result": 0,
            "total_steps": 1,
            "sequence": [0],
            "steps": [{"i": 0, "a": 0, "b": 0, "current": 0, "message": "F(0) = 0"}],
        }

    sequence = [0, 1]
    steps: list[dict[str, Any]] = [
        {"i": 0, "a": 0, "b": 1, "current": 0, "message": "Boshlanish: F(0) = 0"},
        {"i": 1, "a": 0, "b": 1, "current": 1, "message": "Boshlanish: F(1) = 1"},
    ]

    a, b = 0, 1
    for i in range(2, n + 1):
        nxt = a + b
        steps.append(
            {
                "i": i,
                "a": a,
                "b": b,
                "current": nxt,
                "message": f"F({i}) = F({i - 1}) + F({i - 2}) = {b} + {a} = {nxt}",
            }
        )
        sequence.append(nxt)
        a, b = b, nxt

    return {
        "n": n,
        "result": sequence[-1],
        "total_steps": len(steps),
        "sequence": sequence,
        "steps": steps,
    }
