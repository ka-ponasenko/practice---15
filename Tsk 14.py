def numbers(x):
    """
    Recursively prints digits of a natural number in reverse order, one per line.
    
    Args:
        x: Natural number
    """
    # Base case: single digit number
    if x < 10:
        print(x)
    else:
        # Print last digit
        print(x % 10)
        # Recursively process the remaining digits
        numbers(x // 10)


# Примеры использования
if __name__ == "__main__":
    print("numbers(12345):")
    numbers(12345)
