number=int(input("Введіть двоцифрове число:"))

first_digit=number //10
second_digit=number %10

sum_of_squares=first_digit**2+second_digit**2
product_of_digit=first_digit*second_digit

print("Сума квадратів цифр:", sum_of_squares)
print("Добуток цифр:", product_of_digit)