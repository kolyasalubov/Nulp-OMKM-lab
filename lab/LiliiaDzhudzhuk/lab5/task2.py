import array
import random
array_U = array.array("d")
array_V = array.array("d")
array_W = array.array("d")
input_data = input("Введіть 12 елементів масиву U, розділених комою: ").split(",")
if len(input_data) != 12:
    print("Введено не 12 чисел.")
else:
    for item in input_data:
        array_U.append(float(item))
    for i in range (0, 12):
        array_V.append(round(random.uniform(-2.0, 3.0), 2))
    max_element_array_U = max(array_U)
    for element in array_V:
        if element > 0:
            array_W.append(max_element_array_U)
        else:
            array_W.append(element)
    def process_and_print_arrays(name, array):
        print(f"\nМасив {name}:")
        element_greater_than_1 = 0
        for x in array:
            print(f"{x:8.2f}", end="")
            if x > 1:
                element_greater_than_1 += 1
        print(f"\nКількість елементів, більших за 1: {element_greater_than_1}")
    process_and_print_arrays("U", array_U)
    process_and_print_arrays("V", array_V)
    process_and_print_arrays("W", array_W)