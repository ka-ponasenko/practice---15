def ten_to_bin(x) -> str:
    """
    Converts a natural number from decimal to 
    binary system recursively.
    
    Args:
        x: Natural number in decimal system
    
    Returns:
        Binary representation as a string
    """
    if x == 0:
        return "0"
    elif x == 1:
        return "1"
    else:
        return ten_to_bin(x // 2) + str(x % 2)





  