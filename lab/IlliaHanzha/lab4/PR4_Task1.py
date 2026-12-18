import math

a = int(input("Введіть число: "))
b = int(input("Введіть число: "))

total_sum = 0

if a > b:
    print("Error")
    exit()

for i in range(2*a , 4*b + 1):
        if i % 2 == 0:
            total_sum += i
print(f"Результат: {total_sum}")