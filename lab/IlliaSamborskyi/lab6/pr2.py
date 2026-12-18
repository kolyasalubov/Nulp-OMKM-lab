import random

rows_count = 7
columns_count = 5

matrix = []
for row_index in range(rows_count):
    current_row = []
    for column_index in range(columns_count):
        current_row.append(round(random.uniform(-7, 7), 2))
    matrix.append(current_row)

print("Вихідна матриця:")
for current_row in matrix:
    for element in current_row:
        print("%8.2f" % element, end="")
    print()

maximum_value = matrix[0][0]
maximum_row_index = 0
for row_index in range(rows_count):
    for column_index in range(columns_count):
        if matrix[row_index][column_index] > maximum_value:
            maximum_value = matrix[row_index][column_index]
            maximum_row_index = row_index

print("\nМаксимальний елемент %.2f знаходиться в рядку %d" % (maximum_value, maximum_row_index + 1))

temporary_row = matrix[0]
matrix[0] = matrix[maximum_row_index]
matrix[maximum_row_index] = temporary_row

print("\nМатриця після обміну рядків:")
for current_row in matrix:
    for element in current_row:
        print("%8.2f" % element, end="")
    print()