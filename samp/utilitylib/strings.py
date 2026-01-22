"""
String utilities - Common string operations.
"""


class StringUtils:
    """Utilities for string operations."""
    
    @staticmethod
    def reverse_string(text: str) -> str:
        """
        Reverse a string.
        
        Args:
            text: String to reverse
            
        Returns:
            Reversed string
            
        Example:
            >>> StringUtils.reverse_string("hello")
            'olleh'
        """
        return text[::-1]
    
    @staticmethod
    def is_palindrome(text: str) -> bool:
        """
        Check if string is a palindrome.
        
        Args:
            text: String to check
            
        Returns:
            True if palindrome, False otherwise
            
        Example:
            >>> StringUtils.is_palindrome("racecar")
            True
        """
        cleaned = text.lower().replace(" ", "")
        return cleaned == cleaned[::-1]
    
    @staticmethod
    def count_vowels(text: str) -> int:
        """
        Count vowels in a string.
        
        Args:
            text: String to count vowels
            
        Returns:
            Number of vowels
            
        Example:
            >>> StringUtils.count_vowels("hello")
            2
        """
        vowels = "aeiouAEIOU"
        return sum(1 for char in text if char in vowels)
    
    @staticmethod
    def capitalize_words(text: str) -> str:
        """
        Capitalize first letter of each word.
        
        Args:
            text: String to capitalize
            
        Returns:
            Capitalized string
            
        Example:
            >>> StringUtils.capitalize_words("hello world")
            'Hello World'
        """
        return " ".join(word.capitalize() for word in text.split())
    
    @staticmethod
    def remove_duplicates(text: str) -> str:
        """
        Remove duplicate characters while preserving order.
        
        Args:
            text: String to process
            
        Returns:
            String with duplicates removed
            
        Example:
            >>> StringUtils.remove_duplicates("hello")
            'helo'
        """
        seen = set()
        result = []
        for char in text:
            if char not in seen:
                seen.add(char)
                result.append(char)
        return "".join(result)
    
    @staticmethod
    def word_frequency(text: str) -> dict:
        """
        Count frequency of each word.
        
        Args:
            text: String to analyze
            
        Returns:
            Dictionary with word frequencies
            
        Example:
            >>> StringUtils.word_frequency("hello world hello")
            {'hello': 2, 'world': 1}
        """
        words = text.lower().split()
        frequency = {}
        for word in words:
            frequency[word] = frequency.get(word, 0) + 1
        return frequency
