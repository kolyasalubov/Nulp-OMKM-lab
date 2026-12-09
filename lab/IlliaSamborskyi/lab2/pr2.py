import math

x = float(input('Введіть значення x: '))
a = float(input('Введіть параметр a: '))
b = float(input('Введіть параметр b: '))
c = float(input('Введіть параметр c: '))

if x < 1.2:
    y = a * x**5 + b * x + c
    print(f'Результат y = {y:.4f}')
elif x == 1.2:
    y = a / x + math.sqrt(x**2 + 1)
    print(f'Результат y = {y:.4f}')
else:
    denom = math.sqrt(x**2 + 1)
    y = (a + b * x) / denom
    print(f'Результат y = {y:.4f}')
