def comp(a, b, m, n) -> int:
    """
    Recursively finds the length of the longest 
    common subsequence of two strings.
    
    Args:
        a: First string
        b: Second string
        m: Length of first string
        n: Length of second string
    
    Returns:
        Length of the longest common subsequence
    """
    if m == 0 or n == 0:
        return 0
    
    if a[m-1] == b[n-1]:
        return 1 + comp(a, b, m-1, n-1)
    else:
        return max(comp(a, b, m-1, n), comp(a, b, m, n-1))


