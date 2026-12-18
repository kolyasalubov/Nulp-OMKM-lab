import math


def calculate_u(x: float, y: float) -> float:
    return 5 * math.log10(x + y)


def build_values_table(x_from, x_to, x_step, y_from, y_to, y_step):
    x_values_count = round((x_to - x_from) / x_step) + 1
    y_values_count = round((y_to - y_from) / y_step) + 1
    values_table = []
    for y_index in range(y_values_count):
        y = y_from + y_index * y_step
        table_row = []
        for x_index in range(x_values_count):
            x = x_from + x_index * x_step
            table_row.append(calculate_u(x, y))
        values_table.append(table_row)
    return values_table, x_values_count, y_values_count


x_from, x_to, x_step = 1, 3, 0.25
y_from, y_to, y_step = 0, 4, 0.2

values_table, x_values_count, y_values_count = build_values_table(
    x_from, x_to, x_step, y_from, y_to, y_step
)

print("Таблиця значень функції u = 5*lg(x + y)")
print(" y \\ x ", end="")
for x_index in range(x_values_count):
    print(f"{x_from + x_index * x_step:8.2f}", end="")
print()
for y_index in range(y_values_count):
    print(f"{y_from + y_index * y_step:6.2f} ", end="")
    for x_index in range(x_values_count):
        print(f"{values_table[y_index][x_index]:8.3f}", end="")
    print()

smallest_u = largest_u = values_table[0][0]
smallest_x = largest_x = x_from
smallest_y = largest_y = y_from
for y_index in range(y_values_count):
    for x_index in range(x_values_count):
        current_u = values_table[y_index][x_index]
        current_x = x_from + x_index * x_step
        current_y = y_from + y_index * y_step
        if current_u < smallest_u:
            smallest_u, smallest_x, smallest_y = current_u, current_x, current_y
        if current_u > largest_u:
            largest_u, largest_x, largest_y = current_u, current_x, current_y

print()
print(f"Найменше значення: u = {smallest_u:.3f}")
print(f"Досягається при x = {smallest_x:.2f}, y = {smallest_y:.2f}")
print(f"Найбільше значення: u = {largest_u:.3f}")
print(f"Досягається при x = {largest_x:.2f}, y = {largest_y:.2f}")