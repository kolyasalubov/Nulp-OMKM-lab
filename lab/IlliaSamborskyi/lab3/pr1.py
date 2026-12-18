import math

print('Введіть коефіцієнти нерівності:')
a = float(input('a = '))
b = float(input('b = '))
c = float(input('c = '))

d = b * b - 4 * c

if d < 0:
    print(f'x ∈ [{a:.3f}; +inf)')
elif d == 0:
    x0 = -b / 2
    if a < x0:
        print(f'x ∈ [{a:.3f}; {x0:.3f}) U ({x0:.3f}; +inf)')
    elif a == x0:
        print(f'x ∈ ({x0:.3f}; +inf)')
    else:
        print(f'x ∈ [{a:.3f}; +inf)')
else:
    x1 = (-b - math.sqrt(d)) / 2
    x2 = (-b + math.sqrt(d)) / 2
    if a < x1:
        print(f'x ∈ [{a:.3f}; {x1:.3f}) U ({x2:.3f}; +inf)')
    elif a <= x2:
        print(f'x ∈ ({x2:.3f}; +inf)')
    else:
        print(f'x ∈ [{a:.3f}; +inf)')