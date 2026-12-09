import random

ARRAY_SIZE = 15
LOWER_BOUND = -2
UPPER_BOUND = 0

RANDOM_MIN = -5
RANDOM_MAX = 5

def fill_random_array(size, min_value, max_value):
    array = []
    for _ in range(size):
        value = round(random.uniform(min_value, max_value), 2)
        array.append(value)
    return array

def build_array_c(array_a, array_b):
    size = len(array_a)
    array_c = []
    for index in range(size):
        array_c.append(array_a[size - 1 - index] + array_b[index])
    return array_c

def sum_in_interval(array, lower, upper):
    total = 0.0
    for value in array:
        if lower < value < upper:
            total += value
    return total

def print_array(name, array):
    print(f"{name} = [" + ", ".join(f"{value:.2f}" for value in array) + "]")

def print_interval_sum(name, total):
    print(f"Sum of elements of {name} in ({LOWER_BOUND}; {UPPER_BOUND}) = {total:.2f}")

def main():
    array_a = fill_random_array(ARRAY_SIZE, RANDOM_MIN, RANDOM_MAX)
    array_b = fill_random_array(ARRAY_SIZE, RANDOM_MIN, RANDOM_MAX)
    array_c = build_array_c(array_a, array_b)

    arrays = {"A": array_a, "B": array_b, "C": array_c}

    for name, array in arrays.items():
        print_array(name, array)
        total = sum_in_interval(array, LOWER_BOUND, UPPER_BOUND)
        print_interval_sum(name, total)
        print()

main()