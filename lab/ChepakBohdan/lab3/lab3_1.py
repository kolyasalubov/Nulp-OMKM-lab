import math

print("Розв'язування нерівності: (x^2 - a*x + b) / (x + c) <= 0")

a = float(input("Введіть коефіцієнт a: "))
b = float(input("Введіть коефіцієнт b: "))
c = float(input("Введіть коефіцієнт c: "))

D = a**2 - 4 * b
x0 = -c  # Точка розриву знаменника (x != -c)

if D < 0:
    print(f"Розв'язок: x ∈ (-∞, {x0:.2f})")

elif math.isclose(D, 0, abs_tol=1e-9):
    x1 = a / 2
    if math.isclose(x1, x0, abs_tol=1e-9) or x1 < x0:
        print(f"Розв'язок: x ∈ (-∞, {x0:.2f})")
    else:
        print(f"Розв'язок: x ∈ (-∞, {x0:.2f}) ∪ {{{x1:.2f}}}")

else:  # D > 0
    x1 = (a - math.sqrt(D)) / 2
    x2 = (a + math.sqrt(D)) / 2

    if math.isclose(x0, x1, abs_tol=1e-9):
        print(f"Розв'язок: x ∈ (-∞, {x0:.2f}) ∪ ({x0:.2f}, {x2:.2f}]")
    elif math.isclose(x0, x2, abs_tol=1e-9):
        print(f"Розв'язок: x ∈ (-∞, {x1:.2f}]")
    elif x0 < x1:
        print(f"Розв'язок: x ∈ (-∞, {x0:.2f}) ∪ [{x1:.2f}, {x2:.2f}]")
    elif x1 < x0 < x2:
        print(f"Розв'язок: x ∈ (-∞, {x1:.2f}] ∪ ({x0:.2f}, {x2:.2f}]")
    else:  # x0 > x2
        print(f"Розв'язок: x ∈ (-∞, {x1:.2f}] ∪ [{x2:.2f}, {x0:.2f})")
