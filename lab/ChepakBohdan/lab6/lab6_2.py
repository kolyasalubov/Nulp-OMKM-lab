
rows = 7
cols = 6

A = [
    [14, 25,  8, 19, 31, 12],
    [42, 11, 17, 23,  5, 38],
    [ 9, 34, 27, 15, 44, 21],
    [56, 18, 10, 29, 13, 47],
    [23, 41, 36,  7, 28, 16],
    [61, 14, 22, 33, 19, 50],
    [35, 29, 45, 11, 24,  6]
]

choice = input('Бажаєте ввести матрицю з клавіатури? (так/ні): ')
if choice == 'так':
    for i in range(rows):
        for j in range(cols):
            A[i][j] = int(input(f'A[{i}][{j}] = '))

print('\nВихідна матриця (7x6):')
for i in range(rows):
    for j in range(cols):
        print('%5d' % A[i][j], end='')
    print()
    
for i in range(rows - 1):
    for j in range(i + 1, rows):
        if A[i][0] < A[j][0]:
            tmp = A[i]
            A[i] = A[j]
            A[j] = tmp

print('\nПеретворена матриця (за спаданням 1-го стовпця):')
for i in range(rows):
    for j in range(cols):
        print('%5d' % A[i][j], end='')
    print()
