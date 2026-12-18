number_to_reverse = int(input("Введіть трицифрове натуральне число: "))

ones = number_to_reverse % 10
tens = (number_to_reverse // 10) % 10
hundreds = number_to_reverse // 100

reversed_number = (ones * 100) + (tens * 10) + hundreds

print("Обернене число:", reversed_number)