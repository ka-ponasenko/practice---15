def ten_to_n(x, n) -> str:
    """
    Converts a natural number from decimal to base-n system recursively.
    
    Args:
        x: Natural number in decimal system
        n: Base (2 ≤ n ≤ 16)
    
    Returns:
        Number in base-n system as a string
    """
    digits = "0123456789ABCDEF"
    
    if n < 2 or n > 16:
        n = 2
    
    if x == 0:
        return "0"
    if x < n:
        return digits[x]
    
    return ten_to_n(x // n, n) + digits[x % n]








