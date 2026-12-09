import math

x_start = 0
x_end = 3
x_step = 0.5
y_start = 0
y_end = 2
y_step = 0.1

x_count = int(round((x_end - x_start) / x_step)) + 1
y_count = int(round((y_end - y_start) / y_step)) + 1

function_table = []
for row_index in range(y_count):
    y_value = y_start + row_index * y_step
    current_row = []
    for column_index in range(x_count):
        x_value = x_start + column_index * x_step
        u_value = math.sqrt(2 * x_value * y_value + 4 * y_value ** 3)
        current_row.append(u_value)
    function_table.append(current_row)

minimum_value = function_table[0][0]
maximum_value = function_table[0][0]
total_sum = 0.0
for row_index in range(y_count):
    for column_index in range(x_count):
        current_value = function_table[row_index][column_index]
        total_sum += current_value
        if current_value < minimum_value:
            minimum_value = current_value
        if current_value > maximum_value:
            maximum_value = current_value
average_value = total_sum / (x_count * y_count)

print("Найменше значення  = %8.3f" % minimum_value)
print("Найбільше значення = %8.3f" % maximum_value)
print("Середнє значення   = %8.3f" % average_value)
print()

print("%8s" % "y \\ x", end="")
for column_index in range(x_count):
    print("%8.2f" % (x_start + column_index * x_step), end="")
print()
for row_index in range(y_count):
    print("%8.2f" % (y_start + row_index * y_step), end="")
    for column_index in range(x_count):
        print("%8.3f" % function_table[row_index][column_index], end="")
    print()