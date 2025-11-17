def maxlist(a) -> int:
    """
    Recursively finds the maximum element in a list of integers.
    
    Args:
        a: List of integers
    
    Returns:
        The maximum element in the list
    """
    if len(a) == 1:
        return a[0]

    max_of_rest = maxlist(a[1:])
    return a[0] if a[0] > max_of_rest else max_of_rest

