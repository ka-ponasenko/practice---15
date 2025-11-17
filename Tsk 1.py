def pownum(a, n) -> float:
    """
    Recursively calculates a to the power of n
 
     Args:
        a: a real number (base)
        n: a natural number (exponent)
 
    Returns:
        a to the power of n
    """
    if n == 0:
        return 1
    elif n == 1:
        return a
    else:
        return a * pownum(a, n - 1)

