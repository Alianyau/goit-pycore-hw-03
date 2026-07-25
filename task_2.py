import random
def get_numbers_ticket(min, max, quantity):
    """Генерує набір унікальних випадкових чисел для лотереї."""
    if min < 1 or max > 1000 or quantity < min or quantity > (max - min + 1):
        return []
    
    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)
lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)