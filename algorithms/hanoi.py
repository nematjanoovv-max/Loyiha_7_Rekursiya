"""Xanoy minorasi: rekursiv va iterativ yechimlar hamda harakatlar izi."""

from __future__ import annotations

from typing import Any


def hanoi_recursive(
    n: int,
    source: str = "A",
    target: str = "C",
    auxiliary: str = "B",
) -> list[dict[str, Any]]:
    """Xanoy minorasini rekursiv usulda yechadi va harakatlar ro'yxatini qaytaradi."""
    if n < 1:
        raise ValueError("Disklar soni kamida 1 bo'lishi kerak.")

    moves: list[dict[str, Any]] = []

    def _move(disks: int, src: str, dst: str, aux: str) -> None:
        if disks == 1:
            moves.append({"disk": 1, "from": src, "to": dst})
            return
        _move(disks - 1, src, aux, dst)
        moves.append({"disk": disks, "from": src, "to": dst})
        _move(disks - 1, aux, dst, src)

    _move(n, source, target, auxiliary)
    return moves


def hanoi_iterative(
    n: int,
    source: str = "A",
    target: str = "C",
    auxiliary: str = "B",
) -> list[dict[str, Any]]:
    """Xanoy minorasini iterativ usulda (siklli steklar bilan) yechadi."""
    if n < 1:
        raise ValueError("Disklar soni kamida 1 bo'lishi kerak.")

    rods: dict[str, list[int]] = {
        source: list(range(n, 0, -1)),
        auxiliary: [],
        target: [],
    }

    # Juft disklar soni uchun maqsad va yordamchi ustunlar juftligi almashadi
    if n % 2 == 0:
        pairs = ((source, auxiliary), (source, target), (auxiliary, target))
    else:
        pairs = ((source, target), (source, auxiliary), (auxiliary, target))

    total_moves = (1 << n) - 1
    moves: list[dict[str, Any]] = []

    def _legal_move(rod1: str, rod2: str) -> dict[str, Any]:
        top1 = rods[rod1][-1] if rods[rod1] else None
        top2 = rods[rod2][-1] if rods[rod2] else None
        if top1 is not None and (top2 is None or top1 < top2):
            disk = rods[rod1].pop()
            rods[rod2].append(disk)
            return {"disk": disk, "from": rod1, "to": rod2}
        disk = rods[rod2].pop()
        rods[rod1].append(disk)
        return {"disk": disk, "from": rod2, "to": rod1}

    for step in range(total_moves):
        rod_a, rod_b = pairs[step % 3]
        moves.append(_legal_move(rod_a, rod_b))

    return moves


def trace_hanoi(n: int, mode: str = "recursive") -> dict[str, Any]:
    """Xanoy minorasi uchun har bir qadamdagi ustunlar holatini qaytaradi."""
    if not 1 <= n <= 7:
        raise ValueError("Vizualizatsiya uchun disklar soni 1 dan 7 gacha bo'lishi kerak.")

    if mode == "recursive":
        moves = hanoi_recursive(n)
    elif mode == "iterative":
        moves = hanoi_iterative(n)
    else:
        raise ValueError("Noto'g'ri rejim: 'recursive' yoki 'iterative' tanlang.")

    pegs: dict[str, list[int]] = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": [],
    }
    frames: list[dict[str, Any]] = [
        {
            "step": 0,
            "move": None,
            "line": 1,
            "message": f"Boshlang'ich holat: {n} ta disk A ustunida.",
            "pegs": {k: list(v) for k, v in pegs.items()},
        }
    ]

    for idx, mv in enumerate(moves, start=1):
        disk = pegs[mv["from"]].pop()
        if disk != mv["disk"]:
            raise RuntimeError("Disk tartibida xatolik yuz berdi.")
        if pegs[mv["to"]] and pegs[mv["to"]][-1] < disk:
            raise RuntimeError("Katta diskni kichik disk ustiga qo'yib bo'lmaydi.")
        pegs[mv["to"]].append(disk)
        if mode == "recursive":
            active_line = 3 if mv["disk"] == 1 else 6
        else:
            active_line = 5
        frames.append(
            {
                "step": idx,
                "move": mv,
                "line": active_line,
                "message": f"{idx}-qadam: {mv['disk']}-disk {mv['from']} ustundan {mv['to']} ustunga ko'chirildi.",
                "pegs": {k: list(v) for k, v in pegs.items()},
            }
        )

    return {
        "n": n,
        "mode": mode,
        "total_moves": len(moves),
        "expected_moves": (1 << n) - 1,
        "frames": frames,
    }
