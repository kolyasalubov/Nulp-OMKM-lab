import math

point_x = float(input("Введіть точку x: "))
eps = 0.00001

current_term = point_x
series_sum = 0.0
term_number = 0
terms_count = 0

while abs(current_term) >= eps:
    series_sum += current_term
    terms_count += 1
    term_number += 1
    current_term *= point_x * point_x / ((2 * term_number) * (2 * term_number + 1))

library_value = math.sinh(point_x)
print("Сума ряду =", series_sum)
print("Кількість доданків =", terms_count)
print("math.sinh(x) =", library_value)
print("Різниця =", abs(series_sum - library_value))