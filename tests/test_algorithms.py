"""7-mavzu algoritmlari va HTTP API uchun avtomatik testlar."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from algorithms import (  # noqa: E402
    factorial_iterative,
    factorial_recursive,
    fib_iterative,
    fib_recursive,
    hanoi_iterative,
    hanoi_recursive,
    run_benchmarks,
    trace_factorial_iterative,
    trace_factorial_recursive,
    trace_fib_iterative,
    trace_fib_tree,
    trace_hanoi,
)
from app import handle_api_request  # noqa: E402


class TestAlgorithms(unittest.TestCase):
    def test_factorial_matches(self) -> None:
        for n in range(0, 11):
            self.assertEqual(factorial_recursive(n), factorial_iterative(n))
        self.assertEqual(factorial_recursive(5), 120)

    def test_factorial_trace(self) -> None:
        rec = trace_factorial_recursive(5)
        itr = trace_factorial_iterative(5)
        self.assertEqual(rec["result"], 120)
        self.assertEqual(itr["result"], 120)
        self.assertEqual(rec["steps"][-1]["stack"], [])

    def test_fibonacci_matches(self) -> None:
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        for n, val in enumerate(expected):
            self.assertEqual(fib_recursive(n), val)
            self.assertEqual(fib_iterative(n), val)

    def test_fibonacci_tree_and_repeats(self) -> None:
        tree = trace_fib_tree(5)
        self.assertEqual(tree["result"], 5)
        self.assertEqual(tree["total_calls"], 15)
        self.assertEqual(tree["counts"]["2"], 3)
        itr = trace_fib_iterative(5)
        self.assertEqual(itr["sequence"], [0, 1, 1, 2, 3, 5])
        self.assertEqual(itr["result"], 5)
        self.assertEqual(itr["steps"][-1]["next_a"], 5)
        self.assertEqual(itr["steps"][1]["yangi"], 1)

    def test_hanoi_valid_and_equal_moves(self) -> None:
        for n in range(1, 6):
            rec = hanoi_recursive(n)
            itr = hanoi_iterative(n)
            self.assertEqual(len(rec), (1 << n) - 1)
            self.assertEqual(len(itr), (1 << n) - 1)
            self.assertEqual(rec, itr)
            traced_rec = trace_hanoi(n, "recursive")
            traced_itr = trace_hanoi(n, "iterative")
            self.assertEqual(traced_rec["frames"][-1]["pegs"]["C"], list(range(n, 0, -1)))
            self.assertEqual(traced_itr["frames"][-1]["pegs"]["C"], list(range(n, 0, -1)))

    def test_api_endpoints(self) -> None:
        status, payload = handle_api_request("/api/factorial", "n=5")
        self.assertEqual(status, 200)
        self.assertEqual(payload["recursive"]["result"], 120)

        status, payload = handle_api_request("/api/fibonacci", "n=5")
        self.assertEqual(status, 200)
        self.assertEqual(payload["tree"]["total_calls"], 15)

        status, payload = handle_api_request("/api/hanoi", "n=3&mode=iterative")
        self.assertEqual(status, 200)
        self.assertEqual(payload["total_moves"], 7)

        status, _ = handle_api_request("/api/factorial", "n=99")
        self.assertEqual(status, 400)

    def test_extended_limits(self) -> None:
        status, payload = handle_api_request("/api/factorial", "n=20")
        self.assertEqual(status, 200)
        self.assertEqual(payload["recursive"]["result"], 2432902008176640000)

        status, payload = handle_api_request("/api/fibonacci", "n=10")
        self.assertEqual(status, 200)
        self.assertEqual(payload["tree"]["result"], 55)
        self.assertEqual(payload["tree"]["total_calls"], 177)

        status, payload = handle_api_request("/api/hanoi", "n=10&mode=iterative")
        self.assertEqual(status, 200)
        self.assertEqual(payload["total_moves"], 1023)

    def test_benchmarks_shape(self) -> None:
        data = run_benchmarks()
        self.assertIn("factorial", data)
        self.assertIn("fibonacci", data)
        self.assertIn("hanoi", data)
        self.assertGreater(data["fibonacci"][-1]["recursive_calls"], 100000)


if __name__ == "__main__":
    unittest.main()
