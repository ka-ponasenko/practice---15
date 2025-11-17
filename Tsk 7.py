def nod(a, b) -> int:
    """
    Recursively finds the greatest common divisor (GCD) 
    of two natural numbers using Euclidean algorithm.
    
    Args:
        a: First natural number
        b: Second natural number
    
    Returns:
        The greatest common divisor of a and b
    """
    if b == 0:
        return a
    
    return nod(b, a % b)


