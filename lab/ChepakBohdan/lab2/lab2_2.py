import math

x = float(input("Введіть x: "))
a = float(input("Введіть a: "))

if x > 1:

    value_under_root = a + math.log10(x)
    if value_under_root >= 0:
        y = math.sqrt(value_under_root)
        print("y =", y)
    else:
        print("Помилка: під коренем від'ємне число (a + lg(x) < 0)")

elif abs(x) < 1:
    y = math.asin(x)
    print("y =", y)

else:
    if x < 0 and not a.is_integer():
        print("Помилка: x від'ємне, а a не ціле — x^a не визначено")
    else:
        y = x ** a
        print("y =", y)
