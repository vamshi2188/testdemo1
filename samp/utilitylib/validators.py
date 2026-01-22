"""
Validators - Common validation utilities.
"""

import re
from typing import Any


class Validators:
    """Utilities for data validation."""
    
    @staticmethod
    def is_email(email: str) -> bool:
        """
        Validate email address.
        
        Args:
            email: Email address to validate
            
        Returns:
            True if valid email, False otherwise
            
        Example:
            >>> Validators.is_email("user@example.com")
            True
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def is_phone(phone: str) -> bool:
        """
        Validate phone number (basic US format).
        
        Args:
            phone: Phone number to validate
            
        Returns:
            True if valid phone, False otherwise
            
        Example:
            >>> Validators.is_phone("123-456-7890")
            True
        """
        pattern = r'^(\+1)?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}$'
        return re.match(pattern, phone) is not None
    
    @staticmethod
    def is_url(url: str) -> bool:
        """
        Validate URL.
        
        Args:
            url: URL to validate
            
        Returns:
            True if valid URL, False otherwise
            
        Example:
            >>> Validators.is_url("https://www.example.com")
            True
        """
        pattern = r'^https?://[^\s/$.?#].[^\s]*$'
        return re.match(pattern, url, re.IGNORECASE) is not None
    
    @staticmethod
    def is_strong_password(password: str) -> bool:
        """
        Validate password strength.
        Requirements: min 8 chars, uppercase, lowercase, digit, special char.
        
        Args:
            password: Password to validate
            
        Returns:
            True if strong password, False otherwise
            
        Example:
            >>> Validators.is_strong_password("Abc123!@#")
            True
        """
        if len(password) < 8:
            return False
        
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password)
        
        return has_upper and has_lower and has_digit and has_special
    
    @staticmethod
    def is_ipv4(ip: str) -> bool:
        """
        Validate IPv4 address.
        
        Args:
            ip: IP address to validate
            
        Returns:
            True if valid IPv4, False otherwise
            
        Example:
            >>> Validators.is_ipv4("192.168.1.1")
            True
        """
        pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
        if not re.match(pattern, ip):
            return False
        
        parts = ip.split('.')
        return all(0 <= int(part) <= 255 for part in parts)
    
    @staticmethod
    def is_creditcard(card: str) -> bool:
        """
        Validate credit card number using Luhn algorithm.
        
        Args:
            card: Credit card number to validate
            
        Returns:
            True if valid card number, False otherwise
            
        Example:
            >>> Validators.is_creditcard("4532015112830366")
            True
        """
        # Remove spaces and hyphens
        card = card.replace(" ", "").replace("-", "")
        
        if not card.isdigit() or len(card) < 13:
            return False
        
        # Luhn algorithm
        total = 0
        for i, digit in enumerate(reversed(card)):
            n = int(digit)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n -= 9
            total += n
        
        return total % 10 == 0
    
    @staticmethod
    def is_empty(value: Any) -> bool:
        """
        Check if a value is empty.
        
        Args:
            value: Value to check
            
        Returns:
            True if empty, False otherwise
            
        Example:
            >>> Validators.is_empty("")
            True
        """
        return value is None or (hasattr(value, '__len__') and len(value) == 0)
