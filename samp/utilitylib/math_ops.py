"""
Math utilities - Common mathematical operations.
"""

import math
from typing import Union, List


class MathUtils:
    """Utilities for mathematical operations."""
    
    @staticmethod
    def is_prime(n: int) -> bool:
        """
        Check if a number is prime.
        
        Args:
            n: Number to check
            
        Returns:
            True if prime, False otherwise
            
        Example:
            >>> MathUtils.is_prime(7)
            True
        """
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        
        for i in range(3, int(math.sqrt(n)) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    @staticmethod
    def factorial(n: int) -> int:
        """
        Calculate factorial of n. Examples....
        
        Args:
            n: Non-negative integer
            
        Returns:
            Factorial of n
            
        Example:
            >>> MathUtils.factorial(5)
            120
        """
        if n < 0:
            raise ValueError("Factorial not defined for negative numbers")
        if n == 0 or n == 1:
            return 1
        return n * MathUtils.factorial(n - 1)
    
    @staticmethod
    def fibonacci(n: int) -> int:
        """
        Get the nth Fibonacci number.
        
        Args:
            n: Position in Fibonacci sequence
            
        Returns:
            Fibonacci number at position n
            
        Example:
            >>> MathUtils.fibonacci(5)
            5
        """
        if n <= 0:
            return 0
        if n == 1:
            return 1
        
        a, b = 0, 1
        for _ in range(n - 1):
            a, b = b, a + b
        return b
    
    @staticmethod
    def gcd(a: int, b: int) -> int:
        """
        Calculate greatest common divisor.
        
        Args:
            a: First number
            b: Second number
            
        Returns:
            GCD of a and b
            
        Example:
            >>> MathUtils.gcd(12, 8)
            4
        """
        while b:
            a, b = b, a % b
        return abs(a)
    
    @staticmethod
    def lcm(a: int, b: int) -> int:
        """
        Calculate least common multiple.
        
        Args:
            a: First number
            b: Second number
            
        Returns:
            LCM of a and b
            
        Example:
            >>> MathUtils.lcm(12, 8)
            24
        """
        return abs(a * b) // MathUtils.gcd(a, b)
    
    @staticmethod
    def is_perfect_square(n: int) -> bool:
        """
        Check if a number is a perfect square.
        
        Args:
            n: Number to check
            
        Returns:
            True if perfect square, False otherwise
            
        Example:
            >>> MathUtils.is_perfect_square(16)
            True
        """
        if n < 0:
            return False
        sqrt = int(math.sqrt(n))
        return sqrt * sqrt == n
    
    @staticmethod
    def sum_of_digits(n: int) -> int:
        """
        Calculate sum of digits in a number.
        
        Args:
            n: Number to process
            
        Returns:
            Sum of digits
            
        Example:
            >>> MathUtils.sum_of_digits(123)
            6
        """
        return sum(int(digit) for digit in str(abs(n)))
