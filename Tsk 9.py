def combin(n, k) -> int:
    """
    Recursively computes the binomial coefficient C(n, k) 
    using the recurrence relation.
    
    Args:
        n: Total number of elements
        k: Number of elements to choose
    
    Returns:
        Number of ways to choose k elements from n elements
    """
    if k == 0 or k == n:
        return 1
    if k > n or k < 0:
        return 0
    
    return combin(n - 1, k - 1) + combin(n - 1, k)


