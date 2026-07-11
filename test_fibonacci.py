"""
Test suite for Fibonacci sequence computation module.
"""

import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fibonacci import (
    fibonacci_recursive,
    fibonacci_memoized,
    fibonacci_iterative,
    fibonacci_generator,
    fibonacci_sequence,
    fibonacci_matrix,
    fibonacci_binet,
)


class TestFibonacciCorrectness:
    """Test that all implementations produce correct results."""
    
    # Known Fibonacci values
    FIBONACCI_VALUES = [
        (0, 0), (1, 1), (2, 1), (3, 2), (4, 3), (5, 5),
        (6, 8), (7, 13), (8, 21), (9, 34), (10, 55),
        (11, 89), (12, 144), (13, 233), (14, 377), (15, 610),
        (16, 987), (17, 1597), (18, 2584), (19, 4181), (20, 6765),
    ]
    
    IMPLEMENTATIONS = [
        ("recursive", fibonacci_recursive),
        ("memoized", fibonacci_memoized),
        ("iterative", fibonacci_iterative),
        ("matrix", fibonacci_matrix),
        ("binet", fibonacci_binet),
    ]
    
    def test_known_values(self):
        """Test all implementations against known Fibonacci values."""
        for n, expected in self.FIBONACCI_VALUES:
            for name, func in self.IMPLEMENTATIONS:
                result = func(n)
                assert result == expected, f"{name}: F({n}) = {result}, expected {expected}"
    
    def test_all_implementations_agree(self):
        """Test that all implementations agree for n up to 30."""
        for n in range(31):
            results = [func(n) for _, func in self.IMPLEMENTATIONS]
            assert len(set(results)) == 1, f"Mismatch at n={n}: {results}"
    
    def test_large_n(self):
        """Test implementations with larger values."""
        large_values = [
            (50, 12586269025),
            (100, 354224848179261915075),
        ]
        for n, expected in large_values:
            # Skip recursive for large n
            for name, func in self.IMPLEMENTATIONS:
                if name == "recursive":
                    continue
                result = func(n)
                assert result == expected, f"{name}: F({n}) mismatch"


class TestFibonacciErrors:
    """Test error handling for invalid inputs."""
    
    IMPLEMENTATIONS = [
        fibonacci_recursive,
        fibonacci_memoized,
        fibonacci_iterative,
        fibonacci_matrix,
        fibonacci_binet,
    ]
    
    def test_negative_input(self):
        """All implementations should raise ValueError for negative n."""
        for func in self.IMPLEMENTATIONS:
            with pytest.raises(ValueError):
                func(-1)
            with pytest.raises(ValueError):
                func(-100)
    
    def test_generator_negative(self):
        """Generator should raise ValueError for negative limit."""
        with pytest.raises(ValueError):
            list(fibonacci_generator(-1))
    
    def test_sequence_negative(self):
        """Sequence function should raise ValueError for negative n."""
        with pytest.raises(ValueError):
            fibonacci_sequence(-1)


class TestFibonacciGenerator:
    """Test the generator and sequence functions."""
    
    def test_generator_first_10(self):
        """Test generator yields correct first 10 values."""
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        result = list(fibonacci_generator(9))
        assert result == expected
    
    def test_generator_zero(self):
        """Test generator with limit 0."""
        result = list(fibonacci_generator(0))
        assert result == [0]
    
    def test_sequence_function(self):
        """Test sequence function returns list."""
        result = fibonacci_sequence(10)
        assert isinstance(result, list)
        assert result == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]


class TestFibonacciProperties:
    """Test mathematical properties of Fibonacci numbers."""
    
    def test_sum_of_first_n(self):
        """Sum of first n Fibonacci numbers = F(n+2) - 1."""
        for n in range(1, 20):
            fib_sum = sum(fibonacci_iterative(i) for i in range(n + 1))
            expected = fibonacci_iterative(n + 2) - 1
            assert fib_sum == expected
    
    def test_cassini_identity(self):
        """Cassini's identity: F(n-1)*F(n+1) - F(n)^2 = (-1)^n."""
        for n in range(1, 20):
            lhs = (fibonacci_iterative(n - 1) * fibonacci_iterative(n + 1) 
                   - fibonacci_iterative(n) ** 2)
            rhs = (-1) ** n
            assert lhs == rhs
    
    def test_golden_ratio_convergence(self):
        """Ratio of consecutive Fibonacci numbers approaches golden ratio."""
        import math
        phi = (1 + math.sqrt(5)) / 2
        for n in range(10, 20):
            ratio = fibonacci_iterative(n + 1) / fibonacci_iterative(n)
            assert abs(ratio - phi) < 0.001


if __name__ == "__main__":
    pytest.main([__file__, "-v"])