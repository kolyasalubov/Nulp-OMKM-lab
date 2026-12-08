import math

x = float(input("Введіть x: "))
y = float(input("Введіть y: "))

if x > 0 and y > 0:

    p = math.log(x, 5) + math.log(y, 7)

    q = 5 * x ** y

    z = math.tan(p ** 3 + 12 * q)

    print("z =", z)
else:
    print("Помилка: x та y повинні бути більшими за 0")
