import math

function_table = []

X_MIN = -2; X_MAX = 2; STEP_X = 0.5
Y_MIN = -1; Y_MAX = 1; STEP_Y = 0.1

count_steps_x = int((X_MAX - X_MIN) / STEP_X) + 1
count_steps_y = int((Y_MAX - Y_MIN) / STEP_Y) + 1

print("%8s" % "y / x", end='')

x = X_MIN
for i in range(count_steps_x):
    print("%8.2f" % x, end='')

    x += STEP_X

print()

y = Y_MIN
for i in range(count_steps_y):
    print("%8.2f" % y, end='')

    x = X_MIN
    current_row = []
    for j in range(count_steps_x):
        u = math.sin(x) + math.cos(y)
        print("%8.3f" % u, end='')

        current_row.append(u)
        x += STEP_X
    function_table.append(current_row)
    
    y += STEP_Y
    print()
    
total_sum = 0
min_value = function_table[0][0]
max_value = function_table[0][0]

for i in range(count_steps_y):
    for j in range(count_steps_x):
        total_sum += function_table[i][j]

        if function_table[i][j] < min_value:
            min_value = function_table[i][j]

        if function_table[i][j] > max_value:
            max_value = function_table[i][j]

average_value = total_sum / (count_steps_x * count_steps_y)


print(f"\nМінімальне значення: {min_value:.3f}")
print(f"Максимальне значення: {max_value:.3f}")
print(f"Середнє арифметичне: {average_value:.3f}")