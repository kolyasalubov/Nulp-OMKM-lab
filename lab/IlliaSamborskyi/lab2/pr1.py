import math

x = float(input('Введіть значення x (x > 1): '))
y = float(input('Введіть значення y: '))

if x <= 1:
    print('Помилка: x має бути більше 1!')
else:
    p = math.log10(x) - y**x * math.log(abs(x + math.exp(-4 * y)))
    q = 5 * x**y
    v = math.tan(p**3 + 15 * q)
    print(f'Результат v = {v:.4f}')
