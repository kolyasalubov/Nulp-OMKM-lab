rows = 7
cols = 6

M_array = []
print('Enter array 7x6 (enter space-separated integers):')
for k in range(rows):
    while True:
        line = list(map(int, input('Row %d: ' % (k + 1)).split()))
        if len(line) == cols and all(x > 0 for x in line):
            break
        print('Need exactly %d positive integers, try again.' % cols)
    M_array.append(line)

print('Original array:')
for line in M_array:
    for x in line:
        print('%3i' % x, end='')
    print()

for i in range(rows - 1):
    k_save = i
    for j in range(i + 1, rows):
        if M_array[j][0] > M_array[k_save][0]:
            k_save = j
    M_array[i], M_array[k_save] = M_array[k_save], M_array[i]

print('Result of transformation:')
for line in M_array:
    for x in line:
        print('%3i' % x, end='')
    print()