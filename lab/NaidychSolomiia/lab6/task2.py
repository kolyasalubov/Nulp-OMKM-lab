import random

matrix_p = [[random.randint(-9, 18) for i in range(7)] for j in range(6)]

max_element = matrix_p[0][0]
max_element_column = 0
for i in range(6):
    for j in range(7):
        if matrix_p[i][j] > max_element:
            max_element = matrix_p[i][j]
            max_element_column = j

print("Original matrix:")
for i in range(6):
    for j in range(7):
        print(f"{matrix_p[i][j]:5}", end="")
    print()  
print()

for i in range(6):
    matrix_p[i][0], matrix_p[i][max_element_column] = matrix_p[i][max_element_column], matrix_p[i][0]
print("Changed matrix:")
for i in range(6):
    for j in range(7):
        print(f"{matrix_p[i][j]:5}", end="")
    print()
