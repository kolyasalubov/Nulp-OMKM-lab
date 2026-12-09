X = float(input("Введіть масу шоколадних цукерок X (кг): "))
A = float(input("Введіть вартість шоколадних цукерок A (грн): "))
Y = float(input("Введіть масу ірисок Y (кг): "))
B = float(input("Введіть вартість ірисок B (грн): "))

if X > 0 and A > 0 and Y > 0 and B > 0:
    price_choco = A / X
    price_toffee = B / Y
    ratio = price_choco / price_toffee
    print(f"1 кг шоколадних цукерок коштує: {price_choco:.2f} грн")
    print(f"1 кг ірисок коштує: {price_toffee:.2f} грн")
    print(f"Шоколадні цукерки дорожчі за іриски у {ratio:.2f} разів")
else:
    print("Помилка: усі значення мають бути додатними!")
