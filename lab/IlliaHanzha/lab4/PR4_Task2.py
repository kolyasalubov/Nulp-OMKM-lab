import math

x = float(input("Введіть число: "))
step = 0
summa = 1
term = 1

while term >= 0.00001:
    step += 1
    term = term * (x/step)
    summa += term
print(f"Сумма: {summa:.4f}")
print(f"Кільксть кроків: {step}")