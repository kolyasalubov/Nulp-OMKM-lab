import math


x = float(input("Введіть значення x: "))
a = float(input("Введіть значення a: "))


if x < a:
    
    if 3 * x - a >= 0:
        y = x * math.sqrt(3 * x - a)
        print(f"Результат y = {y}")
    else:
        print("Помилка: під коренем від'ємне число!")
elif x == a:
    y = x * math.cos(a * x)
    print(f"Результат y = {y}")
else:  # випадки, коли x > a
    y = math.exp(-x) * math.cos(a * x)
    print(f"Результат y = {y}")