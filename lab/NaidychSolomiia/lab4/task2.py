import math

x_value = float(input("Enter the value of x: "))

ACCURACY = 0.00001

if -1 < x_value < 1:
    summ = 0
    number_of_elements = 0

    element = 2 * x_value

    while abs(element) >= ACCURACY:
        summ += element
        number_of_elements += 1
        element = 2 * x_value**(2 * number_of_elements + 1) / (2 * number_of_elements + 1)

    value_of_function = math.log((1 + x_value) / (1 - x_value))

    print(f"Series sum: {summ:.6f}")
    print(f"Number of terms: {number_of_elements}")
    print(f"Value from math.log: {value_of_function:.6f}")
    print(f"Difference (error): {abs(summ - value_of_function):.6f}")

else:
    print("The series converges only when -1 < x < 1")