def simmetr(s, i, j) -> bool:
    """
    Recursively checks if substring s[i:j+1] is symmetric (palindrome).
    
    Args:
        s: Input string
        i: Start index (inclusive)
        j: End index (inclusive)
    
    Returns:
        True if substring is symmetric, False otherwise
    """
    if i >= j:
        return True
    
    if s[i] != s[j]:
        return False
    
    return simmetr(s, i + 1, j - 1)


