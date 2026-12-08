print("Введіть коефіцієнти a, b, c та число x:")
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))
x = float(input("x = "))

# Перевірка умови знаменника
denom = a * x + b

if denom == 0:
    print("Помилка: знаменник дорівнює нулю (a*x + b = 0). Вираз не має змісту.")
else:
    # Обчислення лівої частини нерівності
    left_part = (x ** 2) / denom

    # Перевірка виконання нерівності
    if left_part < c:
        print(f"Нерівність виконується! {left_part:.2f} < {c}")
    else:
        print(f"Нерівність НЕ виконується. {left_part:.2f} >= {c}")