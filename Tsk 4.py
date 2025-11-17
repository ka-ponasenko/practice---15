def sum_progress(a1: float, r: float, n: int) -> float:
    """
    Recursively finds the sum of first n terms of an arithmetic progression.
    
    Args:
        a1: The first term of the progression
        r: The common difference of the progression
        n: Number of terms to sum (natural number)
    
    Returns:
        The sum of first n terms of the arithmetic progression
    """
    if n == 1:
        return a1
    
    nth_term = a1 + (n - 1) * r
    sum_previous = sum_progress(a1, r, n - 1)
    return nth_term + sum_previous
