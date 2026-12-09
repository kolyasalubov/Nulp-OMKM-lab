x_start, x_end, x_step = -2, 2, 0.4
y_start, y_end, y_step = -1, 1, 0.1

print("Function: u = 2x^3 + 3y^2")
print(f"x in [{x_start}; {x_end}], step {x_step}")
print(f"y in [{y_start}; {y_end}], step {y_step}")
print()

x_count = round((x_end - x_start) / x_step) + 1
y_count = round((y_end - y_start) / y_step) + 1

table = []
for i in range(y_count):
    y = y_start + i * y_step
    row = []
    for j in range(x_count):
        x = x_start + j * x_step
        row.append(2 * x**3 + 3 * y**2)
    table.append(row)

max_value = table[0][0]
min_value = table[0][0]
total = 0
for i in range(y_count):
    for j in range(x_count):
        value = table[i][j]
        if value > max_value:
            max_value = value
        if value < min_value:
            min_value = value
        total += value
average = total / (x_count * y_count)

print(f"Maximum value: {max_value:.3f}")
print(f"Minimum value: {min_value:.3f}")
print(f"Average value: {average:.3f}")
print()

print("Table of function values:")
for i in range(y_count):
    for j in range(x_count):
        print(f"{table[i][j]:8.3f}", end="")
    print()