import datetime

def get_upcoming_birthdays(users):
    """Визначає, кого з колег потрібно привітати з днем народження протягом наступних 7 днів."""
    today = datetime.datetime.today().date()
    congratulations = []
    
    for user in users:
        birthday = datetime.datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        birthday_this_year = birthday.replace(year=today.year)
        
        if birthday_this_year < today:
            birthday_this_year = birthday.replace(year=today.year + 1)
            
        days_diff = (birthday_this_year - today).days
        
        if 0 <= days_diff <= 7:
            if birthday_this_year.weekday() == 5:
                birthday_this_year += datetime.timedelta(days=2)
            elif birthday_this_year.weekday() == 6:
                birthday_this_year += datetime.timedelta(days=1)
                
            congratulations.append({
                "name": user["name"],
                "congratulation_date": birthday_this_year.strftime("%Y.%m.%d")
            })
            
    return congratulations
users = [
    {"name": "John Doe", "birthday": "1985.01.23"},
    {"name": "Jane Smith", "birthday": "1990.01.27"},
    {"name": "Alex Brown", "birthday": "1995.07.28"},
    {"name": "Elena Green", "birthday": "1988.12.15"},
    {"name": "Max Wilson", "birthday": "1992.07.26"}
]

upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)

