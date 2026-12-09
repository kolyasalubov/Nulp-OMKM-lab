number_x = float(input("Введіть значення X (X > 1): "))
terms_count = int(number_x)
if terms_count == number_x:
    terms_count -= 1
total_sum = 0.0
sign = 1
for index in range(1, terms_count + 1):
    total_sum += sign * number_x / index
    sign = -sign
print("Значення N = %d" % terms_count)
print("Значення суми s = %10.3f" % total_sum)
