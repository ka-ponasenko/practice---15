def degree5(n) -> int:
    """
    Recursively finds the exponent of 5 for a natural number n.
    
    Args:
        n: Natural number to check
    
    Returns:
        The exponent k such that 5^k = n, or -1 if n is not a power of 5
    """
    if n == 1:
        return 0
    
    if n < 1 or n % 5 != 0:
        return -1
    
    result = degree5(n // 5)
    
    if result == -1:
        return -1
    
    return result + 1


