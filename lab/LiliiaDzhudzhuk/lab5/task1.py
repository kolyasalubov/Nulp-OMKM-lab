import array
real_numbers = array.array("d")
input_data = input("Введіть 25 чисел, розділених комою: ").split(",")
if len(input_data) != 25:
    print("Введено не 25 чисел.")
else:
    for item in input_data:
        real_numbers.append(float(item))
    print("Масив:", real_numbers)
    bound_a = float(input("\nВведіть значення лівої межі відрізка a: "))
    bound_b = float(input("\nВведіть значення правої межі відрізка b: "))
    product = 1
    for number in real_numbers:
        if number >= bound_a and number <= bound_b:
            product *= number
    print("\nДобуток елементів, що потрапляють на відрізок: %.5f" % product)