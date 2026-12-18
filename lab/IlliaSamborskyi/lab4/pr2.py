import math
precision = 0.00001
x_value = float(input("Введіть значення x (|x| < 1): "))
current_term = x_value
series_sum = 0.0
terms_count = 0
while abs(current_term) > precision:
    series_sum += current_term
    terms_count += 1
    multiplier = -x_value * x_value * (2 * terms_count - 1) / (2 * terms_count + 1)
    current_term *= multiplier
series_result = math.pi / 2 - series_sum
library_result = math.pi / 2 - math.atan(x_value)
print("Сума ряду f = %12.5f" % series_result)
print("Значення функції g = %12.5f" % library_result)
print("Різниця = %12.8f" % abs(series_result - library_result))
print("Кількість доданків : %5d" % terms_count)