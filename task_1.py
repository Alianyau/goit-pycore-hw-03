import datetime
def get_days_from_today(date):
    """Функція показує кількість днів між заданою датою та поточною датою."""
    try:
        target_date = datetime.datetime.strptime(date, "%Y-%m-%d")
        difference = datetime.datetime.today().date() - target_date.date()
        return difference.days 
    except ValueError:
        return "Неправильний формат дати. Використовуйте формат YYYY-MM-DD."
print(get_days_from_today("2020-10-09"))
print(get_days_from_today("2027-01-01"))
print(get_days_from_today("сьогодні"))