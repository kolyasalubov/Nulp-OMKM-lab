table_values = []

y_start, y_end, y_step = 0, 1, 0.05
x_start, x_end, x_step = 0, 1, 0.2

num_rows = round((y_end - y_start) / y_step) + 1
num_cols = round((x_end - x_start) / x_step) + 1

print("          ", end='')
current_x = x_start
for col in range(num_cols):
    print("     ", end='')
    print(f"{current_x:.3f}", end='')
    current_x += x_step
print()

current_y = y_start
for row_idx in range(num_rows):
    print("     ", end='')
    print(f"{current_y:.3f}", end='')

    current_x = x_start
    current_row = []

    for col_idx in range(num_cols):
        print("     ", end='')
        function_result = ((current_x ** 3) * current_y) + (3 * (current_y ** 3) * current_x)
        print(f"{function_result:.3f}", end='')
        current_row.append(function_result)
        current_x += x_step

    table_values.append(current_row)
    current_y += y_step
    print()

total_sum = 0
min_value = table_values[0][0]
max_value = table_values[0][0]

for row_idx in range(num_rows):
    for col_idx in range(num_cols):
        cell_value = table_values[row_idx][col_idx]
        total_sum += cell_value
        if cell_value < min_value:
            min_value = cell_value
        if cell_value > max_value:
            max_value = cell_value

print()
average_value = total_sum / (num_rows * num_cols)
print(f"min = {min_value:.3f},  max = {max_value:.3f},  avg = {average_value:.3f}")