from datetime import datetime, timedelta

def get_upcoming_birthdays(users):
    today = datetime.today().date()
    result = []

    for user in users:
        # Convert string to date
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()

        # Birthday in current year
        birthday_this_year = birthday.replace(year=today.year)

        # If birthday already passed this year → take next year
        if birthday_this_year < today:
            birthday_this_year = datetime(today.year + 1, birthday.month, birthday.day).date()

        # Difference in days
        diff = (birthday_this_year - today).days

        # Check if within 7 days (including today)
        if diff >= 0 and diff <= 7:
            congratulation_date = birthday_this_year

            # If weekend → перенос на понедельник
            if congratulation_date.weekday() == 5:  # Saturday
                congratulation_date += timedelta(days=2)
            elif congratulation_date.weekday() == 6:  # Sunday
                congratulation_date += timedelta(days=1)

            result.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return result

print("List of upcoming birthdays:", get_upcoming_birthdays([
    {"name": "Alice", "birthday": "1990.05.03"},
    {"name": "Bob", "birthday": "1985.10.10"}
]))  # Example usage