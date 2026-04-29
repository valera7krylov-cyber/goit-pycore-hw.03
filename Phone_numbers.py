import re

def normalize_phone(phone_number: str) -> str:
    """
    Normalizes a phone number to a standard format.
    Keeps only digits and '+' at the beginning.
    Adds '+38' if the country code is missing.
    """

    # Remove all characters except digits and '+'
    cleaned = re.sub(r"[^\d+]", "", phone_number)

    # If number starts with '+', just return it (already international)
    if cleaned.startswith("+"):
        return cleaned

    # If number starts with '380', add '+'
    if cleaned.startswith("380"):
        return "+" + cleaned

    # Otherwise, add '+38' (Ukraine code)
    return "+38" + cleaned

raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

normalized_numbers = [normalize_phone(number) for number in raw_numbers]
print(normalized_numbers)