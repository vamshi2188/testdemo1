"""
Tests for utilitylib package.
"""

import pytest
from utilitylib import StringUtils, ArrayUtils, MathUtils, Validators


class TestStringUtils:
    """Test string utilities."""
    
    def test_reverse_string(self):
        assert StringUtils.reverse_string("hello") == "olleh"
        assert StringUtils.reverse_string("") == ""
    
    def test_is_palindrome(self):
        assert StringUtils.is_palindrome("racecar") is True
        assert StringUtils.is_palindrome("hello") is False
        assert StringUtils.is_palindrome("A man a plan a canal Panama") is True
    
    def test_count_vowels(self):
        assert StringUtils.count_vowels("hello") == 2
        assert StringUtils.count_vowels("aeiou") == 5
    
    def test_capitalize_words(self):
        assert StringUtils.capitalize_words("hello world") == "Hello World"
    
    def test_remove_duplicates(self):
        assert StringUtils.remove_duplicates("hello") == "helo"
    
    def test_word_frequency(self):
        result = StringUtils.word_frequency("hello world hello")
        assert result["hello"] == 2
        assert result["world"] == 1


class TestArrayUtils:
    """Test array utilities."""
    
    def test_find_unique(self):
        assert ArrayUtils.find_unique([1, 2, 2, 3]) == [1, 2, 3]
        assert ArrayUtils.find_unique([]) == []
    
    def test_flatten(self):
        assert ArrayUtils.flatten([[1, 2], [3, 4], 5]) == [1, 2, 3, 4, 5]
    
    def test_rotate_array(self):
        assert ArrayUtils.rotate_array([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    
    def test_find_duplicates(self):
        result = ArrayUtils.find_duplicates([1, 2, 2, 3, 3, 3])
        assert set(result) == {2, 3}
    
    def test_chunk_array(self):
        assert ArrayUtils.chunk_array([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    
    def test_merge_sorted(self):
        assert ArrayUtils.merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    
    def test_find_intersection(self):
        result = ArrayUtils.find_intersection([1, 2, 3], [2, 3, 4])
        assert set(result) == {2, 3}


class TestMathUtils:
    """Test math utilities."""
    
    def test_is_prime(self):
        assert MathUtils.is_prime(7) is True
        assert MathUtils.is_prime(4) is False
        assert MathUtils.is_prime(1) is False
    
    def test_factorial(self):
        assert MathUtils.factorial(5) == 120
        assert MathUtils.factorial(0) == 1
    
    def test_fibonacci(self):
        assert MathUtils.fibonacci(5) == 5
        assert MathUtils.fibonacci(6) == 8
    
    def test_gcd(self):
        assert MathUtils.gcd(12, 8) == 4
        assert MathUtils.gcd(10, 5) == 5
    
    def test_lcm(self):
        assert MathUtils.lcm(12, 8) == 24
    
    def test_is_perfect_square(self):
        assert MathUtils.is_perfect_square(16) is True
        assert MathUtils.is_perfect_square(17) is False
    
    def test_sum_of_digits(self):
        assert MathUtils.sum_of_digits(123) == 6
        assert MathUtils.sum_of_digits(0) == 0


class TestValidators:
    """Test validators."""
    
    def test_is_email(self):
        assert Validators.is_email("user@example.com") is True
        assert Validators.is_email("invalid.email") is False
    
    def test_is_phone(self):
        assert Validators.is_phone("123-456-7890") is True
        assert Validators.is_phone("(123) 456-7890") is True
    
    def test_is_url(self):
        assert Validators.is_url("https://www.example.com") is True
        assert Validators.is_url("invalid url") is False
    
    def test_is_strong_password(self):
        assert Validators.is_strong_password("Abc123!@#") is True
        assert Validators.is_strong_password("weak") is False
    
    def test_is_ipv4(self):
        assert Validators.is_ipv4("192.168.1.1") is True
        assert Validators.is_ipv4("999.999.999.999") is False
    
    def test_is_empty(self):
        assert Validators.is_empty("") is True
        assert Validators.is_empty([]) is True
        assert Validators.is_empty("text") is False


# Run tests with: pytest test_utilitylib.py -v
