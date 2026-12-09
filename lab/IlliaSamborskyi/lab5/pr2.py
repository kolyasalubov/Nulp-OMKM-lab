import math

def squares_sum_of_extremes(values):
    minimum_value = values[0]
    maximum_value = values[0]
    for current_value in values:
        if current_value < minimum_value:
            minimum_value = current_value
        if current_value > maximum_value:
            maximum_value = current_value
    return minimum_value ** 2 + maximum_value ** 2

array_a = []
print("Введіть 10 елементів масиву A:")
for element_index in range(1, 11):
    array_a.append(float(input("A[%d] = " % element_index)))

array_b = []
array_c = []
for element_index in range(1, 11):
    b_value = 20 * math.cos(element_index) - element_index
    array_b.append(b_value)
    array_c.append(b_value - array_a[element_index - 1])

print("\n  k %10s %10s %10s" % ("A", "B", "C"))
for element_index in range(10):
    print("%3d %10.3f %10.3f %10.3f" % (element_index + 1, array_a[element_index], array_b[element_index], array_c[element_index]))

print("\nСума квадратів мінімального та максимального елементів:")
print("масив A: %10.3f" % squares_sum_of_extremes(array_a))
print("масив B: %10.3f" % squares_sum_of_extremes(array_b))
print("масив C: %10.3f" % squares_sum_of_extremes(array_c))