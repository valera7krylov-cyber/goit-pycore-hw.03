import random

def get_numbers_ticket(min: int, max: int, quantity: int) -> list[int]:
    """
    Generates a list of unique random numbers for a lottery.

    :param min: minimum possible number (>= 1)
    :param max: maximum possible number (<= 1000)
    :param quantity: number of values to generate
    :return: sorted list of unique random numbers or an empty list if input is invalid
    """

    # Input validation
    if (
        not isinstance(min, int) or
        not isinstance(max, int) or
        not isinstance(quantity, int) or
        min < 1 or
        max > 1000 or
        min > max or
        quantity < 1 or
        quantity > (max - min + 1)
    ):
        return []

    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)

print("Your lucky numbers are:", get_numbers_ticket(1, 49, 6))
# Example usage

print("Your lucky numbers are:", get_numbers_ticket(1, 36, 5))
# Example usage
