def ind_maxlist(a, start=0) -> int:
    """
    Recursively finds the index of the maximum element in a list of integers.
    
    Args:
        a: List of integers
        start: Starting index for recursion (default 0)
    
    Returns:
        Index of the maximum element in the list
    """
    if start == len(a) - 1:
        return start
    
    max_index_rest = ind_maxlist(a, start + 1)
    
    if a[start] > a[max_index_rest]:
        return start
    else:
        return max_index_rest


