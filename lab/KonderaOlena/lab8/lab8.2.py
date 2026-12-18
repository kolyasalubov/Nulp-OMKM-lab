import random

def fill_array():
    arr = []
    for i in range(12):
        x = round(random.uniform(-50, 50), 2)
        arr.append(x)
    return arr

def print_array(name, arr):
    print("Масив", name, ":", arr)

def find_closest(arr):
    best_i = 0
    min_diff = abs(arr[0] - 1)

    for i in range(len(arr)):
        if abs(arr[i] - 1) < min_diff:
            min_diff = abs(arr[i] - 1)
            best_i = i

    return best_i + 1  # +1, щоб номер рахувався з 1, а не з 0

A = fill_array()
B = fill_array()

C = []
for i in range(12):
    val = max(abs(A[i]), 2 * B[i])
    C.append(round(val, 2))

print_array("A", A)
print_array("B", B)
print_array("C", C)

print("Номер найближчого до 1 у масиві A:", find_closest(A))
print("Номер найближчого до 1 у масиві B:", find_closest(B))
print("Номер найближчого до 1 у масиві C:", find_closest(C))