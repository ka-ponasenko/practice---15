def search(a, x) -> int:
    """
    Recursively checks if integer x is present in list a.
    
    Args:
        a: List of integers
        x: Integer to search for
    
    Returns:
        1 if x is found in a, 0 otherwise
    """
    if len(a) == 0:
        return 0
    
    if a[0] == x:
        return 1
    
    return search(a[1:], x)
