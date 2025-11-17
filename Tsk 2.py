def count(n: int) -> int:
    """
    Recursively counts the number of digits in a natural number.
    
    Args:
        n (int): A natural number (positive integer)
    
    Returns:
        int: The number of digits in the given number
    """
    if n == 0:
        return 0
    
    if n < 10:
        return 1
    else:
        return 1 + count(n // 10)