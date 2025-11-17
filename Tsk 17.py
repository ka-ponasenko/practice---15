def function1(x: int) -> int:
    """
    Determines if a natural number is prime recursively.
    
    Args:
        x: Natural number to check
    
    Returns:
        1 if the number is prime, 0 otherwise
    """
    if x < 2:
        return 0
    if x == 2:
        return 1
    

    def is_divisible(n: int, divisor: int) -> int:
        if divisor * divisor > n:
            return 0
        if n % divisor == 0:
            return 1
        return is_divisible(n, divisor + 1)
    
    return 0 if is_divisible(x, 2) else 1

