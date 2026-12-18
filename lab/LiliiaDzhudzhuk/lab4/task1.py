import math

natural_number_n = input("Введіть натуральне число: ")
if not natural_number_n.isdigit() or int(natural_number_n) <= 0:
    print("Число n не є натуральним.")
else:
    natural_number_n = int(natural_number_n)
    total_sum = 0
    for i in range(1, natural_number_n + 1):
        total_sum += i / math.factorial(i)
    print("Сума дорівнює %.5f" % total_sum)