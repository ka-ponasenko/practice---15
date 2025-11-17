def mod_number(a, b) -> int:
    """
    Recursively finds the remainder of division of 
    natural number a by natural number b.
    
    Args:
        a: Dividend (natural number)
        b: Divisor (natural number)
    
    Returns:
        The remainder of a divided by b
    """
    if a < b:
        return a
    return mod_number(a - b, b)


