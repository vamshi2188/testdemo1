"""
Example usage of utilitylib package.
"""

from utilitylib import StringUtils, ArrayUtils, MathUtils, Validators


def main():
    print("\n" + "="*60)
    print("  UTILITYLIB - USAGE EXAMPLES")
    print("="*60)
    
    # String Examples
    print("\n1. STRING UTILITIES")
    print("-" * 60)
    print(f"Reverse 'hello': {StringUtils.reverse_string('hello')}")
    print(f"Is 'racecar' palindrome? {StringUtils.is_palindrome('racecar')}")
    print(f"Vowels in 'hello': {StringUtils.count_vowels('hello')}")
    print(f"Capitalize 'hello world': {StringUtils.capitalize_words('hello world')}")
    print(f"Remove duplicates 'hello': {StringUtils.remove_duplicates('hello')}")
    print(f"Word frequency 'hello world hello': {StringUtils.word_frequency('hello world hello')}")
    
    # Array Examples
    print("\n2. ARRAY UTILITIES")
    print("-" * 60)
    print(f"Unique elements [1,2,2,3]: {ArrayUtils.find_unique([1, 2, 2, 3])}")
    print(f"Flatten [[1,2],[3,4],5]: {ArrayUtils.flatten([[1, 2], [3, 4], 5])}")
    print(f"Rotate [1,2,3,4,5] by 2: {ArrayUtils.rotate_array([1, 2, 3, 4, 5], 2)}")
    print(f"Duplicates [1,2,2,3,3]: {ArrayUtils.find_duplicates([1, 2, 2, 3, 3])}")
    print(f"Chunk [1,2,3,4,5] size 2: {ArrayUtils.chunk_array([1, 2, 3, 4, 5], 2)}")
    print(f"Merge sorted [1,3] [2,4]: {ArrayUtils.merge_sorted([1, 3], [2, 4])}")
    print(f"Intersection [1,2,3] [2,3,4]: {ArrayUtils.find_intersection([1, 2, 3], [2, 3, 4])}")
    
    # Math Examples
    print("\n3. MATH UTILITIES")
    print("-" * 60)
    print(f"Is 7 prime? {MathUtils.is_prime(7)}")
    print(f"Factorial 5: {MathUtils.factorial(5)}")
    print(f"Fibonacci 10: {MathUtils.fibonacci(10)}")
    print(f"GCD(12, 8): {MathUtils.gcd(12, 8)}")
    print(f"LCM(12, 8): {MathUtils.lcm(12, 8)}")
    print(f"Is 16 perfect square? {MathUtils.is_perfect_square(16)}")
    print(f"Sum of digits 123: {MathUtils.sum_of_digits(123)}")
    
    # Validators Examples
    print("\n4. VALIDATORS")
    print("-" * 60)
    print(f"Valid email 'user@example.com'? {Validators.is_email('user@example.com')}")
    print(f"Valid phone '123-456-7890'? {Validators.is_phone('123-456-7890')}")
    print(f"Valid URL 'https://example.com'? {Validators.is_url('https://example.com')}")
    print(f"Strong password 'Abc123!@#'? {Validators.is_strong_password('Abc123!@#')}")
    print(f"Valid IPv4 '192.168.1.1'? {Validators.is_ipv4('192.168.1.1')}")
    print(f"Is empty ''? {Validators.is_empty('')}")
    
    print("\n" + "="*60)
    print("  END OF EXAMPLES")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
