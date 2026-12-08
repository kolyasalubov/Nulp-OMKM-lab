def calc_part(p, q):
    riznytsya = p**2 - q**2

    if riznytsya < 0:
        return -((-riznytsya) ** (1 / 3))
    else:
        return riznytsya ** (1 / 3)

v = float(input("Введіть v: "))
u = float(input("Введіть u: "))
b = float(input("Введіть b: "))
a = float(input("Введіть a: "))

chiselnyk1 = calc_part(v, u)
znamennik1 = calc_part(b, a)
chiselnyk2 = calc_part(b, v)
znamennik2 = calc_part(a, u)

if znamennik1 == 0 or znamennik2 == 0:
    print("Помилка: ділення на нуль! Введіть інші числа (b != a та a != u).")
else:
    y = (chiselnyk1 / znamennik1) - (chiselnyk2 / znamennik2)
    print("Результат y =", round(y, 4))