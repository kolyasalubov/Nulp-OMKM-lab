import math

def f(v, x):
    res = v ** math.sin(x)
    return res

v = float(input('Введіть значення v (v > 0): '))
p = float(input('Введіть значення p: '))
q = float(input('Введіть значення q: '))

if v <= 0:
    print('Помилка: за умовою задачі значення v має бути більшим за 0.')
else:
    numerator = f(v, p) - f(v, q)     
    denominator = f(v, p) + f(v, q)    
    
    if denominator == 0:
        print('Помилка: ділення на нуль неможливе.')
    else:
        y = numerator / denominator
        print('Значення виразу y = %.4f' % y)
