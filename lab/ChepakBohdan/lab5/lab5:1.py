import array

mas = array.array('i')

print('Введіть 22 цілих числа:')
for i in range(0, 22):
    mas.append(int(input()))

print('Введіть межі відрізка a та b (b > a):')
a = int(input('a = '))
b = int(input('b = '))

s = 0
for x in mas:
    if x < a or x > b:
        s = s + x

print('Сума елементів поза відрізком [%d; %d]: %d' % (a, b, s))
