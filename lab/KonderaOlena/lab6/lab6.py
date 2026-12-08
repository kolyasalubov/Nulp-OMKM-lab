import math

x_start, x_end, step_x = 0.0, 3.0, 0.5
y_start, y_end, step_y = -3.0, 1.0, 0.2

# Створюємо списки значень для x та y
x_list = []
x = x_start
while x <= x_end + 1e-9:
    x_list.append(round(x, 2))
    x += step_x

y_list = []
y = y_start
while y <= y_end + 1e-9:
    y_list.append(round(y, 2))
    y += step_y

# Обчислюємо двовимірний масив (матрицю)
table = []
all_values = []

for x in x_list:
    row = []
    for y in y_list:
        val = math.sqrt(x**2 + 4 * (y**2))
        row.append(val)
        all_values.append(val)
    table.append(row)

min_val = min(all_values)
max_val = max(all_values)
avg_val = sum(all_values) / len(all_values)

print(f"Найбільше значення: {max_val:.4f}")
print(f"Найменше значення:  {min_val:.4f}")
print(f"Середнє значення:   {avg_val:.4f}\n")

print("Таблиця значень:")
for row in table:
    for val in row:
        print(f"{val:6.2f}", end=" ")
    print()