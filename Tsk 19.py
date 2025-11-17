def count(a, b) -> int:
    """
    Recursively counts the number of squares that 
    can be cut from a rectangle.
    Each time the largest possible square is cut.
    
    Args:
        a: Length of the rectangle
        b: Width of the rectangle
    
    Returns:
        Number of squares that can be cut
    """
    if a < b:
        a, b = b, a
    

    if b == 0:
        return 0
    
    squares_count = a // b
    
    remaining = a % b
    
    if remaining == 0:
        return squares_count
    else:
        return squares_count + count(b, remaining)

