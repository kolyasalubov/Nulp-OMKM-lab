import array
import math

U = array.array('d')
V = array.array('d')
W = array.array('d')

print('Введіть 12 елементів масиву U:')
for i in range(0, 12):
    U.append(float(input()))

for i in range(0, 12):
    k = i + 1
    vk = 11 * math.sin(math.sqrt((k + 3) ** 3))
    V.append(vk)
    
    wk = max(U[i] / V[i], V[i] / U[i])
    W.append(wk)

print('Масив U:')
s_u = 0.0
for d in U:
    print('%8.2f' % d, end=' ')
    if abs(d) < 1:
        s_u = s_u + d
print()
print('Сума елементів U з модулем < 1: %8.2f' % s_u)

print('Масив V:')
s_v = 0.0
for d in V:
    print('%8.2f' % d, end=' ')
    if abs(d) < 1:
        s_v = s_v + d
print()
print('Сума елементів V з модулем < 1: %8.2f' % s_v)

print('Масив W:')
s_w = 0.0
for d in W:
    print('%8.2f' % d, end=' ')
    if abs(d) < 1:
        s_w = s_w + d
print()
print('Сума елементів W з модулем < 1: %8.2f' % s_w)
