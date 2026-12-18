count_of_factors = int(input("Введіть кількість множників N: "))

product = 1.0
for factor_number in range(1, count_of_factors + 1):
    product *= 1 + 0.1 * factor_number

print("Добуток =", product)