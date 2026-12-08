def calculate_average(numbers):
    if not numbers:
        return 0  # или None — чтобы не ловить деление на ноль на пустом списке
    return sum(numbers) / len(numbers)
