"""
utilitylib - A lightweight utility library with common functions.

A collection of helpful utilities for:
- String operations
- Array/List operations
- Math operations
- File handling
- Data processing
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__license__ = "MIT"

from .strings import StringUtils
from .arrays import ArrayUtils
from .math_ops import MathUtils
from .validators import Validators

__all__ = [
    'StringUtils',
    'ArrayUtils',
    'MathUtils',
    'Validators',
]
