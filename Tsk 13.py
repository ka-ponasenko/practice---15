def odd_list(a, n) -> list:
    """
    Recursively returns a list of even numbers from the input list.
    
    Args:
        a: List of integers
        n: Number of elements to process (length or remaining length)
    
    Returns:
        List containing only even numbers from the input list
    """
    if n == 0:
        return []
    
    current_element = a[n-1]
    
    result = odd_list(a, n-1)
    
    if current_element % 2 == 0:
        result.append(current_element)
    
    return result


