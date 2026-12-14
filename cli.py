"""7-mavzu: Rekursiya (Faktorial, Fibonachchi, Xanoy minorasi) — Konsol (CLI) varianti."""

from __future__ import annotations

from algorithms import (
    factorial_iterative,
    factorial_recursive,
    fib_iterative,
    hanoi_iterative,
    hanoi_recursive,
    run_benchmarks,
)
from algorithms.fibonacci import fib_recursive_with_count


def _read_int(prompt: str, min_val: int, max_val: int) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            val = int(raw)
        except ValueError:
            print("Iltimos, butun son kiriting.")
            continue
        if min_val <= val <= max_val:
            return val
        print(f"Son {min_val} dan {max_val} gacha bo'lishi kerak.")


def menu_factorial() -> None:
    n = _read_int("n ni kiriting (0..20): ", 0, 20)
    rec = factorial_recursive(n)
    itr = factorial_iterative(n)
    print(f"\nRekursiv: {n}! = {rec}")
    print(f"Iterativ: {n}! = {itr}")


def menu_fibonacci() -> None:
    n = _read_int("n ni kiriting (0..35): ", 0, 35)
    rec, calls = fib_recursive_with_count(n)
    itr = fib_iterative(n)
    print(f"\nRekursiv: F({n}) = {rec} (jami {calls:,} marta funksiya chaqirildi)")
    print(f"Iterativ: F({n}) = {itr} (sikl qadamlari: {max(1, n - 1)})")


def menu_hanoi() -> None:
    n = _read_int("Disklar sonini kiriting (1..6): ", 1, 6)
    mode = input("Usulni tanlang (1 - Rekursiv, 2 - Iterativ): ").strip()
    moves = hanoi_iterative(n) if mode == "2" else hanoi_recursive(n)
    label = "Iterativ" if mode == "2" else "Rekursiv"
    print(f"\n{label} usul ({len(moves)} qadam):")
    for idx, mv in enumerate(moves, start=1):
        print(f"  {idx:2d}. {mv['disk']}-disk: {mv['from']} -> {mv['to']}")


def menu_benchmark() -> None:
    print("\nO'lchov ketmoqda...")
    data = run_benchmarks()

    print("\n--- Faktorial ---")
    print(f"{'n':>5} | {'Rekursiv (ms)':>14} | {'Iterativ (ms)':>14}")
    for r in data["factorial"]:
        print(f"{r['n']:>5} | {r['recursive_ms']:>14.4f} | {r['iterative_ms']:>14.4f}")

    print("\n--- Fibonachchi ---")
    print(f"{'n':>5} | {'Chaqiruvlar':>12} | {'Rekursiv (ms)':>14} | {'Iterativ (ms)':>14}")
    for r in data["fibonacci"]:
        print(
            f"{r['n']:>5} | {r['recursive_calls']:>12,} | "
            f"{r['recursive_ms']:>14.4f} | {r['iterative_ms']:>14.4f}"
        )

    print("\n--- Xanoy minorasi ---")
    print(f"{'n':>5} | {'Qadamlar':>10} | {'Rekursiv (ms)':>14} | {'Iterativ (ms)':>14}")
    for r in data["hanoi"]:
        print(
            f"{r['n']:>5} | {r['moves']:>10,} | "
            f"{r['recursive_ms']:>14.4f} | {r['iterative_ms']:>14.4f}"
        )


def main() -> None:
    while True:
        print("\n=== 7-MAVZU: REKURSIYA LOYIHASI (KONSOL) ===")
        print("1. Faktorial (rekursiv vs iterativ)")
        print("2. Fibonachchi (rekursiv vs iterativ)")
        print("3. Xanoy minorasi (rekursiv vs iterativ)")
        print("4. Umumiy tezlik solishtirish (Benchmark)")
        print("0. Chiqish")

        choice = input("Tanlang: ").strip()
        if choice == "1":
            menu_factorial()
        elif choice == "2":
            menu_fibonacci()
        elif choice == "3":
            menu_hanoi()
        elif choice == "4":
            menu_benchmark()
        elif choice == "0":
            print("Xayr!")
            break
        else:
            print("Noto'g'ri tanlov.")


if __name__ == "__main__":
    main()
