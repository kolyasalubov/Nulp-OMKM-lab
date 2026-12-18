import math

x_1 = []
y_1 = []
matrix = []


for step in range(6):
    x = round(float(-1.0 + step * 0.4),2)
    x_1.append(x)

for step in range(21):
    y = round(float(-1.0 + step * 0.1),2)
    y_1.append(y)

for x in x_1:
    row = []
    for y in y_1:
        u = round(2 * x**2 + 3 * y**2, 2)
        row.append(u)
    matrix.append(row)
max_val = matrix[0][0]
min_val = matrix[0][0]
total_sum = 0
count = 0

for row in matrix:
    for value in row:
        if value > max_val:
            max_val = value
        if value < min_val:
            min_val = value
        total_sum += value
        count += 1
        
print(matrix)
medium = round(total_sum / count, 2)
print(f"Найбільше: {max_val}")
print(f"Найменше: {min_val}")
print(f"Середнє арифметичне: {medium}")

print(row)