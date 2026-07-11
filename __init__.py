"""
Fibonacci Sequence Computation Package
=======================================

Multiple implementations of Fibonacci sequence computation with
comprehensive documentation and benchmarks.

Available functions:
- fibonacci_recursive: Naive O(2^n) recursion (educational)
- fibonacci_memoized: Top-down DP with LRU cache O(n)
- fibonacci_iterative: Bottom-up DP O(n) time, O(1) space (recommended)
- fibonacci_generator: Memory-efficient generator
- fibonacci_sequence: Returns list of F(0) to F(n)
- fibonacci_matrix: O(log n) matrix exponentiation (for large n)
- fibonacci_binet: O(1) closed-form formula (limited precision)
- benchmark_fibonacci: Compare implementation performance

Example:
    >>> from fibonacci import fibonacci_iterative, fibonacci_matrix
    >>> fibonacci_iterative(100)
    354224848179261915075
    >>> fibonacci_matrix(10000)  # Very fast for large n
"""

from .fibonacci import (
    fibonacci_recursive,
    fibonacci_memoized,
    fibonacci_iterative,
    fibonacci_generator,
    fibonacci_sequence,
    fibonacci_matrix,
    fibonacci_binet,
    benchmark_fibonacci,
)

__version__ = "1.0.0"
__author__ = "Midhun Exeter"
__license__ = "MIT"
__all__ = [
    "fibonacci_recursive",
    "fibonacci_memoized",
    "fibonacci_iterative",
    "fibonacci_generator",
    "fibonacci_sequence",
    "fibonacci_matrix",
    "fibonacci_binet",
    "benchmark_fibonacci",
]