def fib(k) -> int:
    """
    Recursively computes the k-th term of the Fibonacci sequence.
    
    Args:
        k: The position in Fibonacci sequence (non-negative integer)
    
    Returns:
        The k-th Fibonacci number
    """
    if k == 0:
        return 0
    elif k == 1:
        return 1
    
    return fib(k - 1) + fib(k - 2)


