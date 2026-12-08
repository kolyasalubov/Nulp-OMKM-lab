SIZE = 12  

def input_array(name, size):
    arr = []
    print(f'Введіть {size} дійсних елементів масиву {name}:')
    for i in range(size):
        el = float(input(f'  {name}[{i + 1}] = '))
        arr.append(el)
    return arr

def find_min(arr):
    min_val = arr[0]
    for el in arr:
        if el < min_val:
            min_val = el
    return min_val

def build_array_S(arr_P, min_M):
    arr_S = []
    for el in arr_P:
        if el > 0:
            arr_S.append(min_M)
        else:
            arr_S.append(el)
    return arr_S

def print_array(name, arr):
    print(f'Масив {name}: ', end='')
    for el in arr:
        print('%6.2f' % el, end=' ')
    print()

def find_max_number(arr):
    max_idx = 0
    for i in range(1, len(arr)):
        if arr[i] > arr[max_idx]:
            max_idx = i
    return max_idx + 1

M = input_array('M', SIZE)
print()
P = input_array('P', SIZE)

min_el_M = find_min(M)
S = build_array_S(P, min_el_M)

print('\n--- Результати обчислень ---')
print(f'Мінімальний елемент масиву M: {min_el_M:.2f}\n')

print_array('M', M)
print('Номер максимального елемента в масиві M:', find_max_number(M), '\n')

print_array('P', P)
print('Номер максимального елемента в масиві P:', find_max_number(P), '\n')

print_array('S', S)
print('Номер максимального елемента в масиві S:', find_max_number(S))
