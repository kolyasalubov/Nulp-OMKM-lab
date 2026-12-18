import math

def create_array(p_value, q_value):
    result_array = []
    for k in range(1, 12):
        element = (-1) ** k * math.sqrt((k + p_value) * (k - q_value) ** 2)
        result_array.append(element)
    return result_array

def print_array(values):
    for element in values:
        print("%7.2f" % element, end="")
    print()

def max_minus_average(values):
    return max(values) - sum(values) / len(values)

array_names = ["U", "V", "W"]
all_arrays = []
for array_name in array_names:
    p_value = float(input("Масив %s: введіть p (p >= -1): " % array_name))
    q_value = float(input("Масив %s: введіть q: " % array_name))
    all_arrays.append(create_array(p_value, q_value))

for index in range(3):
    print("\nМасив %s:" % array_names[index])
    print_array(all_arrays[index])
    print("Максимум мінус середнє: %.3f" % max_minus_average(all_arrays[index]))
