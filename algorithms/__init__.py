"""7-mavzu: Rekursiya (Faktorial, Fibonachchi, Xanoy minorasi) algoritmlari."""

from .factorial import (
    factorial_iterative,
    factorial_recursive,
    trace_factorial_iterative,
    trace_factorial_recursive,
)
from .fibonacci import (
    fib_iterative,
    fib_recursive,
    trace_fib_iterative,
    trace_fib_tree,
)
from .hanoi import (
    hanoi_iterative,
    hanoi_recursive,
    trace_hanoi,
)
from .benchmark import run_benchmarks

__all__ = [
    "factorial_recursive",
    "factorial_iterative",
    "trace_factorial_recursive",
    "trace_factorial_iterative",
    "fib_recursive",
    "fib_iterative",
    "trace_fib_tree",
    "trace_fib_iterative",
    "hanoi_recursive",
    "hanoi_iterative",
    "trace_hanoi",
    "run_benchmarks",
]
