import random

matrix = []
last_element = -1

for i in range(5):
    row = []
    for j in range(6):
        save = random.randint(-10,10)
        row.append(save)
    matrix.append(row)

print(f"Вхідна матриця: {matrix}")

for row in matrix:
    min_inx = 0
    for j in range(len(row)):
        if row[j]<row[min_inx]:
            min_inx = j
    row[min_inx], row[last_element] = row[last_element], row[min_inx]

print(f"Перетворена матриця: {matrix}")
