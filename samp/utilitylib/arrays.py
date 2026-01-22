"""
Array utilities - Common array/list operations.
"""

from typing import List, Any, Callable


class ArrayUtils:
    """Utilities for array/list operations."""
    
    @staticmethod
    def find_unique(arr: List) -> List:
        """
        Find unique elements in array preserving order.
        
        Args:
            arr: List to process
            
        Returns:
            List with unique elements
            
        Example:
            >>> ArrayUtils.find_unique([1, 2, 2, 3, 1])
            [1, 2, 3]
        """
        seen = set()
        result = []
        for item in arr:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result
    
    @staticmethod
    def flatten(nested_list: List) -> List:
        """
        Flatten a nested list into a single level.
        
        Args:
            nested_list: List containing nested elements
            
        Returns:
            Flattened list
            
        Example:
            >>> ArrayUtils.flatten([[1, 2], [3, 4], 5])
            [1, 2, 3, 4, 5]
        """
        result = []
        for item in nested_list:
            if isinstance(item, list):
                result.extend(ArrayUtils.flatten(item))
            else:
                result.append(item)
        return result
    
    @staticmethod
    def rotate_array(arr: List, k: int) -> List:
        """
        Rotate array by k positions to the right.
        
        Args:
            arr: List to rotate
            k: Number of positions to rotate
            
        Returns:
            Rotated list
            
        Example:
            >>> ArrayUtils.rotate_array([1, 2, 3, 4, 5], 2)
            [4, 5, 1, 2, 3]
        """
        if not arr:
            return arr
        k = k % len(arr)
        return arr[-k:] + arr[:-k] if k else arr
    
    @staticmethod
    def find_duplicates(arr: List) -> List:
        """
        Find duplicate elements in array.
        
        Args:
            arr: List to check
            
        Returns:
            List of duplicate elements
            
        Example:
            >>> ArrayUtils.find_duplicates([1, 2, 2, 3, 3, 3])
            [2, 3]
        """
        seen = set()
        duplicates = set()
        for item in arr:
            if item in seen:
                duplicates.add(item)
            else:
                seen.add(item)
        return list(duplicates)
    
    @staticmethod
    def chunk_array(arr: List, chunk_size: int) -> List[List]:
        """
        Split array into chunks of specified size.
        
        Args:
            arr: List to chunk
            chunk_size: Size of each chunk
            
        Returns:
            List of chunks
            
        Example:
            >>> ArrayUtils.chunk_array([1, 2, 3, 4, 5], 2)
            [[1, 2], [3, 4], [5]]
        """
        return [arr[i:i + chunk_size] for i in range(0, len(arr), chunk_size)]
    
    @staticmethod
    def merge_sorted(arr1: List, arr2: List) -> List:
        """
        Merge two sorted arrays into one sorted array.
        
        Args:
            arr1: First sorted list
            arr2: Second sorted list
            
        Returns:
            Merged sorted list
            
        Example:
            >>> ArrayUtils.merge_sorted([1, 3, 5], [2, 4, 6])
            [1, 2, 3, 4, 5, 6]
        """
        result = []
        i, j = 0, 0
        
        while i < len(arr1) and j < len(arr2):
            if arr1[i] <= arr2[j]:
                result.append(arr1[i])
                i += 1
            else:
                result.append(arr2[j])
                j += 1
        
        result.extend(arr1[i:])
        result.extend(arr2[j:])
        
        return result
    
    @staticmethod
    def find_intersection(arr1: List, arr2: List) -> List:
        """
        Find common elements between two arrays.
        
        Args:
            arr1: First list
            arr2: Second list
            
        Returns:
            List of common elements
            
        Example:
            >>> ArrayUtils.find_intersection([1, 2, 3], [2, 3, 4])
            [2, 3]
        """
        return list(set(arr1) & set(arr2))
