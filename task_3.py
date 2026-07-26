import re

def normalize_phone(phone_number):
    """Нормалізує телефонні номери до стандартного формату для SMS."""
    #Змінив вираз із r"^\d+" на r"\D"
    cleaned_number = re.sub(r"\D", "", phone_number)
    
    # Оскільки плюси тепер видалені, перевіряємо наявність коду,elif більше не актуальний
    if cleaned_number.startswith("380"):
        return "+" + cleaned_number  # Обов'язково повертаємо з плюсом!
    else:
        return "+38" + cleaned_number
raw_numbers = [
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів:", sanitized_numbers)