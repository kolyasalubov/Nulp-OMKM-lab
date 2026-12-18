import math

x = float(input("Введіть x (x > 0): "))
eps = float(input("Введіть точність eps (наприклад, 0.0001): "))

# Перевірка допустимості значення x
if x <= 0:
    print("Помилка: x має бути більшим за 0!")
else:
    # Базовий вираз t = (x - 1) / (x + 1)
    t = (x - 1) / (x + 1)

    total_sum = 0
    k = 1

    # Перший доданок ряду
    term = (1 / (2 * k - 1)) * (t ** (2 * k - 1))

    # Цикл додає доданки, поки вони більші за точність eps
    while abs(term) > eps:
        total_sum += term
        k += 1
        term = (1 / (2 * k - 1)) * (t ** (2 * k - 1))

    # Помножуємо суму на 2 згідно з формулою
    result = 2 * total_sum

    print(f"Обчислено через ряд: ln({x}) = {result}")
    print(f"Точне значення (math.log): ln({x}) = {math.log(x)}")