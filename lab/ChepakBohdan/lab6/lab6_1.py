import math

M = []

x1 = -3.0; x2 = 3.0; hx = 1.0
y1 = -2.0; y2 = 2.0; hy = 0.2

kx = round((x2 - x1) / hx) + 1
ky = round((y2 - y1) / hy) + 1

y = y1
for i in range(0, ky):
    x = x1
    tmp = []  
    for j in range(0, kx):
        u = 5 * math.sin(x + y)
        if abs(u) < 1e-9:
            u = 0.0
        tmp.append(u)
        x = round(x + hx, 6)
    M.append(tmp)
    y = round(y + hy, 6)

s = 0.0
min_val = M[0][0]
max_val = M[0][0]

for i in range(0, ky):
    for j in range(0, kx):
        s += M[i][j]
        if M[i][j] < min_val:
            min_val = M[i][j]
        if M[i][j] > max_val:
            max_val = M[i][j]

avg_val = s / (kx * ky)
if abs(avg_val) < 1e-9:
    avg_val = 0.0

print('Найменше значення (min) = %.3f' % min_val)
print('Найбільше значення (max) = %.3f' % max_val)
print('Середнє арифметичне (avg) = %.3f' % avg_val)
print()

print('Таблиця значень функції u = 5*sin(x + y):')
print('%8s' % 'y \\ x', end='')
x = x1
for i in range(0, kx):
    print('%8.2f' % x, end='')
    x = round(x + hx, 6)
print()

y = y1
for i in range(0, ky):
    print('%8.2f' % y, end='')
    for j in range(0, kx):
        print('%8.3f' % M[i][j], end='')
    print()
    y = round(y + hy, 6)
