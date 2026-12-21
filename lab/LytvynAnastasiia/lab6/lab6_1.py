import math
M_array = []

x1 = -3; x2 = 3; hx = 1
y1 = -2; y2 = 2; hy = 0.2

kx = int(round((x2 - x1) / hx)) + 1
ky = int(round((y2 - y1) / hy)) + 1

for i in range(ky):
    y = y1 + i * hy
    temporary = []                     
    for j in range(kx):
        x = x1 + j * hx
        u = 5 * math.sin(x + y)
        temporary.append(u)
    M_array.append(temporary)

s_sum = 0
mn = M_array[0][0]

mx = M_array[0][0]
for i in range(ky):
    for j in range(kx):
        s_sum += M_array[i][j]
        if M_array[i][j] < mn:
            mn = M_array[i][j]
        if M_array[i][j] > mx:
            mx = M_array[i][j]
avg = s_sum / (kx * ky)

print('min = %8.3f' % mn, end='')
print(',   max = %8.3f' % mx, end='')
print(',   avg = %8.3f' % avg)
print()

print('%10s' % 'y\\x', end='')
for j in range(kx):
    print('%10.2f' % (x1 + j * hx), end='') 
print()

for i in range(ky):
    print('%10.2f' % (y1 + i * hy), end='')   
    for j in range(kx):
        print('%10.3f' % M_array    [i][j], end='')
    print()