"""
Functional helper utilities for data transformation and composition.
Provides pure functions for common operations without side effects.
"""

from typing import Callable, List, Dict, Any, TypeVar
from functools import reduce

T = TypeVar('T')
U = TypeVar('U')


def compose(*functions: Callable) -> Callable:
    """
    Compose multiple functions into a single function.
    Functions are applied right to left: compose(f, g, h)(x) = f(g(h(x)))
    
    Args:
        *functions: Variable number of functions to compose
        
    Returns:
        Callable: Composed function
        
    Example:
        >>> add_one = lambda x: x + 1
        >>> double = lambda x: x * 2
        >>> composed = compose(double, add_one)
        >>> composed(3)  # (3 + 1) * 2 = 8
        8
    """
    def composed(arg):
        return reduce(lambda acc, func: func(acc), reversed(functions), arg)
    return composed


def pipe(*functions: Callable) -> Callable:
    """
    Pipe multiple functions into a single function.
    Functions are applied left to right: pipe(f, g, h)(x) = h(g(f(x)))
    
    Args:
        *functions: Variable number of functions to pipe
        
    Returns:
        Callable: Piped function
        
    Example:
        >>> add_one = lambda x: x + 1
        >>> double = lambda x: x * 2
        >>> piped = pipe(add_one, double)
        >>> piped(3)  # (3 + 1) * 2 = 8
        8
    """
    def piped(arg):
        return reduce(lambda acc, func: func(acc), functions, arg)
    return piped


def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """
    Safely divide two numbers, returning a default value if denominator is zero.
    
    Args:
        numerator: The number to divide
        denominator: The number to divide by
        default: Value to return if division by zero occurs
        
    Returns:
        float: Result of division or default value
        
    Example:
        >>> safe_divide(10, 2)
        5.0
        >>> safe_divide(10, 0, default=0.0)
        0.0
    """
    return numerator / denominator if denominator != 0 else default


def filter_dict(predicate: Callable[[str, Any], bool], data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Filter dictionary items based on a predicate function.
    
    Args:
        predicate: Function that takes key and value and returns boolean
        data: Dictionary to filter
        
    Returns:
        Dict: Filtered dictionary
        
    Example:
        >>> d = {'a': 1, 'b': 2, 'c': 3}
        >>> filter_dict(lambda k, v: v > 1, d)
        {'b': 2, 'c': 3}
    """
    return {k: v for k, v in data.items() if predicate(k, v)}


def map_dict(func: Callable[[Any], Any], data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Apply a function to all values in a dictionary.
    
    Args:
        func: Function to apply to each value
        data: Dictionary to transform
        
    Returns:
        Dict: Dictionary with transformed values
        
    Example:
        >>> d = {'a': 1, 'b': 2, 'c': 3}
        >>> map_dict(lambda x: x * 2, d)
        {'a': 2, 'b': 4, 'c': 6}
    """
    return {k: func(v) for k, v in data.items()}


def flatten_list(nested_list: List[List[T]]) -> List[T]:
    """
    Flatten a list of lists into a single list.
    
    Args:
        nested_list: List containing sublists
        
    Returns:
        List: Flattened list
        
    Example:
        >>> flatten_list([[1, 2], [3, 4], [5]])
        [1, 2, 3, 4, 5]
    """
    return [item for sublist in nested_list for item in sublist]


def group_by(key_func: Callable[[T], U], items: List[T]) -> Dict[U, List[T]]:
    """
    Group items by a key function.
    
    Args:
        key_func: Function to extract grouping key from items
        items: List of items to group
        
    Returns:
        Dict: Dictionary mapping keys to lists of items
        
    Example:
        >>> items = [1, 2, 3, 4, 5, 6]
        >>> group_by(lambda x: x % 2, items)
        {1: [1, 3, 5], 0: [2, 4, 6]}
    """
    result: Dict[U, List[T]] = {}
    for item in items:
        key = key_func(item)
        if key not in result:
            result[key] = []
        result[key].append(item)
    return result