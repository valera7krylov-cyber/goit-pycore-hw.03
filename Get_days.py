from datetime import datetime

def get_days_from_today(date: str) -> int:
    """
    Returns the number of days between a given date and the current date.

    :param date: date in format 'YYYY-MM-DD'
    :return: integer number of days (may be negative)

    """
    try:
        # Convert a string to a datetime object
        given_date = datetime.strptime(date, "%Y-%m-%d").date()
        
        # Get the current date (without time)
        today = datetime.today().date()
        
        # Difference between dates
        delta = today - given_date
        
        return delta.days

    except ValueError:
        raise ValueError("Invalid date format. Use 'YYYY-MM-DD'")
print(get_days_from_today("2021-10-09"))  # Example usage



