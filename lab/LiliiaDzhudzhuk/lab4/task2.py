import math
epsilon = 0.00001

variable_x = float(input("Введіть значення змінної x: "))

total_sum = variable_x ** 3
current_term = variable_x ** 3
step_count = 2

while abs(current_term) >= epsilon:
    total_sum += current_term
    current_term *= (- (variable_x * 2) * (3 ** (2 * step_count + 1) - 3) 
                     / ((3 ** (2 * step_count -1) - 3) * 2 
                        * step_count * (2 * step_count + 1)))
    step_count += 1


library_function = math.sin(variable_x) ** 3

print("Сума ряду = %.5f" % total_sum)
print("Значення функції f = %.5f" % library_function)
print("Кількість доданків: %d." % step_count)