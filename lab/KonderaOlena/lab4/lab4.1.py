n = int(input("Введіть натуральне число N: "))
x = float(input("Введіть дійсне число X: "))

# Перевірка ділення на нуль
if x == 0:
    print("Помилка: X не може дорівнювати нулю!")
else:
    total_sum = 0

    # Один цикл від 1 до N включно
    for i in range(1, n + 1):
        total_sum += 1 / (x ** i)

    print(f"Сума дорівнює: {total_sum}")