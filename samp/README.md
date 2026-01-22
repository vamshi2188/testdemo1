# utilitylib

A lightweight Python utility library with common functions for strings, arrays, math operations, and data validation.

## Installation

### Install from source (in development)
```bash
cd samp
pip install -e .
```

## Features

### String Utilities (`StringUtils`)
- `reverse_string()` - Reverse a string
- `is_palindrome()` - Check if string is a palindrome
- `count_vowels()` - Count vowels in a string
- `capitalize_words()` - Capitalize each word
- `remove_duplicates()` - Remove duplicate characters
- `word_frequency()` - Count word frequencies

### Array Utilities (`ArrayUtils`)
- `find_unique()` - Find unique elements
- `flatten()` - Flatten nested lists
- `rotate_array()` - Rotate array by k positions
- `find_duplicates()` - Find duplicate elements
- `chunk_array()` - Split array into chunks
- `merge_sorted()` - Merge sorted arrays
- `find_intersection()` - Find common elements

### Math Utilities (`MathUtils`)
- `is_prime()` - Check if number is prime
- `factorial()` - Calculate factorial
- `fibonacci()` - Get Fibonacci number
- `gcd()` - Greatest common divisor
- `lcm()` - Least common multiple
- `is_perfect_square()` - Check if perfect square
- `sum_of_digits()` - Sum digits of a number

### Validators (`Validators`)
- `is_email()` - Validate email address
- `is_phone()` - Validate phone number
- `is_url()` - Validate URL
- `is_strong_password()` - Check password strength
- `is_ipv4()` - Validate IPv4 address
- `is_creditcard()` - Validate credit card
- `is_empty()` - Check if value is empty

## Usage

```python
from utilitylib import StringUtils, ArrayUtils, MathUtils, Validators

# String operations
print(StringUtils.reverse_string("hello"))  # 'olleh'
print(StringUtils.is_palindrome("racecar"))  # True

# Array operations
print(ArrayUtils.find_unique([1, 2, 2, 3]))  # [1, 2, 3]
print(ArrayUtils.flatten([[1, 2], [3, 4]]))  # [1, 2, 3, 4]

# Math operations
print(MathUtils.is_prime(7))  # True
print(MathUtils.fibonacci(5))  # 5

# Validation
print(Validators.is_email("user@example.com"))  # True
print(Validators.is_strong_password("Abc123!@#"))  # True
```

## Requirements

- Python 3.8+

## License

MIT License - see LICENSE file for details

## Contributing

Contributions welcome! Please feel free to submit pull requests.
