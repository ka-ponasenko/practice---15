def find_nth_term(first_term, difference, term_number)-> float:
    """
    Recursively finds the n-th term of an arithmetic progression.
    
    Args:
        first_term: The first term of the progression
        difference: The common difference between terms  
        term_number: The term number to find (natural number)
    
    Returns:
        The n-th term of the arithmetic progression
    """
    if term_number == 1:
        return first_term
    
    previous_term = find_nth_term(first_term, difference, term_number - 1)
    current_term = previous_term + difference
    return current_term




