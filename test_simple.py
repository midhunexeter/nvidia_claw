#!/usr/bin/env python3
"""Simple test script for Fibonacci module (without pytest)."""

import sys
sys.path.insert(0, '/sandbox/fibonacci')

from fibonacci import (
    fibonacci_recursive,
    fibonacci_memoized,
    fibonacci_iterative,
    fibonacci_generator,
    fibonacci_sequence,
    fibonacci_matrix,
    fibonacci_binet,
)

def test_basic():
    """Test basic correctness for small values."""
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    
    for i, exp in enumerate(expected):
        for func in [fibonacci_recursive, fibonacci_memoized, fibonacci_iterative, 
                     fibonacci_matrix, fibonacci_binet]:
            result = func(i)
            assert result == exp, f"{func.__name__}({i}) = {result}, expected {exp}"
        print(f"✓ F({i}) = {exp}")
    
    print("\nAll basic tests passed!")

def test_generator():
    """Test generator function."""
    result = list(fibonacci_generator(10))
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    assert result == expected, f"Generator: {result} != {expected}"
    print(f"✓ Generator test passed")

def test_sequence():
    """Test sequence function."""
    result = fibonacci_sequence(10)
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    assert result == expected, f"Sequence: {result} != {expected}"
    print(f"✓ Sequence test passed")

def test_large_values():
    """Test larger values with fast algorithms."""
    # F(50) = 12586269025
    expected_50 = 12586269025
    
    for func in [fibonacci_memoized, fibonacci_iterative, fibonacci_matrix]:
        result = func(50)
        assert result == expected_50, f"{func.__name__}(50) = {result}, expected {expected_50}"
    print(f"✓ F(50) = {expected_50}")
    
    # Test very large n with matrix exponentiation
    result_100 = fibonacci_matrix(100)
    expected_100 = 354224848179261915075
    assert result_100 == expected_100, f"F(100) = {result_100}, expected {expected_100}"
    print(f"✓ F(100) = {expected_100}")
    
    # Test F(500) with matrix (very fast)
    result_500 = fibonacci_matrix(500)
    expected_500 = 139423224561697880139724382870407283950070256587697307264108962948325571622863290691557658876222521294125
    assert result_500 == expected_500, f"F(500) mismatch"
    print(f"✓ F(500) computed correctly ({len(str(result_500))} digits)")

def test_error_handling():
    """Test error handling for negative inputs."""
    for func in [fibonacci_recursive, fibonacci_memoized, fibonacci_iterative,
                 fibonacci_matrix, fibonacci_binet, fibonacci_sequence]:
        try:
            func(-1)
            assert False, f"{func.__name__} should raise ValueError for negative input"
        except ValueError:
            pass
    # Generator raises on iteration, not on call
    try:
        list(fibonacci_generator(-1))
        assert False, "fibonacci_generator should raise ValueError for negative input"
    except ValueError:
        pass
    print("✓ Error handling tests passed")

def test_binet_precision():
    """Test Binet's formula precision limits."""
    # Binet works exactly up to F(70) due to floating point precision
    for i in range(71):
        assert fibonacci_binet(i) == fibonacci_iterative(i), f"Binet mismatch at {i}"
    print("✓ Binet formula precise up to F(70)")

def benchmark():
    """Simple benchmark of different algorithms."""
    import time
    
    n = 35
    print(f"\nBenchmarking F({n}):")
    
    # Iterative
    start = time.perf_counter()
    result = fibonacci_iterative(n)
    elapsed = time.perf_counter() - start
    print(f"  Iterative:  {elapsed*1000:.2f} ms -> {result}")
    
    # Memoized
    start = time.perf_counter()
    result = fibonacci_memoized(n)
    elapsed = time.perf_counter() - start
    print(f"  Memoized:   {elapsed*1000:.2f} ms -> {result}")
    
    # Matrix
    start = time.perf_counter()
    result = fibonacci_matrix(n)
    elapsed = time.perf_counter() - start
    print(f"  Matrix:     {elapsed*1000:.2f} ms -> {result}")
    
    # Recursive (only for small n)
    n_small = 20
    start = time.perf_counter()
    result = fibonacci_recursive(n_small)
    elapsed = time.perf_counter() - start
    print(f"  Recursive ({n_small}): {elapsed*1000:.2f} ms -> {result}")

if __name__ == "__main__":
    print("Running Fibonacci tests...\n")
    
    test_basic()
    test_generator()
    test_sequence()
    test_large_values()
    test_error_handling()
    test_binet_precision()
    benchmark()
    
    print("\n✅ All tests passed!")