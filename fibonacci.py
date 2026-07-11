"""
Fibonacci Sequence Computation Module
======================================

This module provides multiple implementations of the Fibonacci sequence
computation, ranging from naive recursive to optimized iterative and
matrix exponentiation approaches.

The Fibonacci sequence is defined as:
    F(0) = 0
    F(1) = 1
    F(n) = F(n-1) + F(n-2) for n >= 2

Author: Midhun Exeter
License: MIT
"""

from functools import lru_cache
from typing import Generator, List, Union
import time


def fibonacci_recursive(n: int) -> int:
    """
    Compute the nth Fibonacci number using naive recursion.
    
    Time Complexity: O(2^n) - exponential
    Space Complexity: O(n) - call stack depth
    
    Args:
        n: The index of the Fibonacci number to compute (n >= 0)
        
    Returns:
        The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
        
    Example:
        >>> fibonacci_recursive(10)
        55
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_memoized(n: int) -> int:
    """
    Compute the nth Fibonacci number using memoization (top-down DP).
    
    Time Complexity: O(n) - each value computed once
    Space Complexity: O(n) - memoization cache + call stack
    
    Args:
        n: The index of the Fibonacci number to compute (n >= 0)
        
    Returns:
        The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
        
    Example:
        >>> fibonacci_memoized(50)
        12586269025
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    
    @lru_cache(maxsize=None)
    def _fib(k: int) -> int:
        if k <= 1:
            return k
        return _fib(k - 1) + _fib(k - 2)
    
    return _fib(n)


def fibonacci_iterative(n: int) -> int:
    """
    Compute the nth Fibonacci number using bottom-up dynamic programming.
    
    Time Complexity: O(n) - single pass
    Space Complexity: O(1) - constant space
    
    This is the most practical implementation for general use.
    
    Args:
        n: The index of the Fibonacci number to compute (n >= 0)
        
    Returns:
        The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
        
    Example:
        >>> fibonacci_iterative(100)
        354224848179261915075
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_generator(limit: int) -> Generator[int, None, None]:
    """
    Generate Fibonacci numbers up to the given limit (inclusive).
    
    Time Complexity: O(limit)
    Space Complexity: O(1) - generator yields one value at a time
    
    Args:
        limit: Maximum index to generate (inclusive, >= 0)
        
    Yields:
        Fibonacci numbers F(0) through F(limit)
        
    Raises:
        ValueError: If limit is negative
        
    Example:
        >>> list(fibonacci_generator(10))
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    """
    if limit < 0:
        raise ValueError("limit must be non-negative")
    
    a, b = 0, 1
    for i in range(limit + 1):
        yield a
        a, b = b, a + b


def fibonacci_sequence(n: int) -> List[int]:
    """
    Return a list of Fibonacci numbers from F(0) to F(n).
    
    Args:
        n: Maximum index (inclusive, >= 0)
        
    Returns:
        List of Fibonacci numbers [F(0), F(1), ..., F(n)]
        
    Raises:
        ValueError: If n is negative
    """
    return list(fibonacci_generator(n))


def fibonacci_matrix(n: int) -> int:
    """
    Compute the nth Fibonacci number using matrix exponentiation.
    
    Uses the identity:
        [[1, 1], [1, 0]]^n = [[F(n+1), F(n)], [F(n), F(n-1)]]
    
    Time Complexity: O(log n) - exponentiation by squaring
    Space Complexity: O(log n) - recursion depth / O(1) iterative
    
    Most efficient for very large n.
    
    Args:
        n: The index of the Fibonacci number to compute (n >= 0)
        
    Returns:
        The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
        
    Example:
        >>> fibonacci_matrix(1000)  # Very fast even for large n
        434665576869374564356885276750406258025646605...
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    
    def matrix_multiply(a: list, b: list) -> list:
        """Multiply two 2x2 matrices."""
        return [
            [a[0][0]*b[0][0] + a[0][1]*b[1][0], a[0][0]*b[0][1] + a[0][1]*b[1][1]],
            [a[1][0]*b[0][0] + a[1][1]*b[1][0], a[1][0]*b[0][1] + a[1][1]*b[1][1]]
        ]
    
    def matrix_power(matrix: list, power: int) -> list:
        """Raise matrix to power using exponentiation by squaring."""
        result = [[1, 0], [0, 1]]  # Identity matrix
        base = matrix
        
        while power > 0:
            if power % 2 == 1:
                result = matrix_multiply(result, base)
            base = matrix_multiply(base, base)
            power //= 2
        return result
    
    # Base Fibonacci matrix
    fib_matrix = [[1, 1], [1, 0]]
    result = matrix_power(fib_matrix, n)
    return result[0][1]


def fibonacci_binet(n: int) -> int:
    """
    Compute the nth Fibonacci number using Binet's formula (closed form).
    
    F(n) = (φ^n - ψ^n) / √5
    where φ = (1 + √5) / 2 (golden ratio), ψ = (1 - √5) / 2
    
    Time Complexity: O(1) - constant time
    Space Complexity: O(1)
    
    Note: Floating-point precision limits accuracy for large n (n > ~70).
    
    Args:
        n: The index of the Fibonacci number to compute (n >= 0)
        
    Returns:
        The nth Fibonacci number (rounded to nearest integer)
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    
    import math
    sqrt5 = math.sqrt(5)
    phi = (1 + sqrt5) / 2
    psi = (1 - sqrt5) / 2
    
    return round((phi**n - psi**n) / sqrt5)


def benchmark_fibonacci(n: int, iterations: int = 100) -> dict:
    """
    Benchmark different Fibonacci implementations.
    
    Args:
        n: Fibonacci index to compute
        iterations: Number of iterations for timing
        
    Returns:
        Dictionary with implementation names and average times in microseconds
    """
    implementations = {
        "recursive": fibonacci_recursive,
        "memoized": fibonacci_memoized,
        "iterative": fibonacci_iterative,
        "matrix": fibonacci_matrix,
        "binet": fibonacci_binet,
    }
    
    results = {}
    for name, func in implementations.items():
        # Skip recursive for large n (too slow)
        if name == "recursive" and n > 30:
            results[name] = "skipped (too slow)"
            continue
            
        times = []
        for _ in range(iterations):
            start = time.perf_counter()
            func(n)
            end = time.perf_counter()
            times.append((end - start) * 1_000_000)  # microseconds
        
        results[name] = sum(times) / len(times)
    
    return results


# Demo and testing
if __name__ == "__main__":
    print("=" * 60)
    print("Fibonacci Sequence Computation Demo")
    print("=" * 60)
    
    # Test correctness
    print("\n1. Correctness Tests (n=0 to 15):")
    for n in range(16):
        results = {
            "recursive": fibonacci_recursive(n),
            "memoized": fibonacci_memoized(n),
            "iterative": fibonacci_iterative(n),
            "matrix": fibonacci_matrix(n),
            "binet": fibonacci_binet(n),
        }
        # Verify all implementations agree
        assert len(set(results.values())) == 1, f"Mismatch at n={n}: {results}"
        print(f"  F({n:2d}) = {results['iterative']}")
    
    # Test generator
    print("\n2. Generator (first 20):")
    print(f"  {list(fibonacci_generator(19))}")
    
    # Test sequence function
    print("\n3. Sequence function (n=15):")
    print(f"  {fibonacci_sequence(15)}")
    
    # Large n test
    print("\n4. Large n test (n=1000):")
    print(f"  F(1000) has {len(str(fibonacci_iterative(1000)))} digits")
    print(f"  Matrix method: F(1000) = {str(fibonacci_matrix(1000))[:50]}...")
    
    # Benchmark
    print("\n5. Benchmark (n=30, 100 iterations):")
    bench = benchmark_fibonacci(30, 100)
    for name, time_us in bench.items():
        if isinstance(time_us, (int, float)):
            print(f"  {name:12s}: {time_us:>10.2f} µs")
        else:
            print(f"  {name:12s}: {time_us}")
    
    print("\n" + "=" * 60)
    print("All tests passed!")
    print("=" * 60)