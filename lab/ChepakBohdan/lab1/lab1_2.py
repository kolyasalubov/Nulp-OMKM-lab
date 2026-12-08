number = int(input("Введіть трицифрове число: "))

units = number % 10         
tens = (number // 10) % 10   

print(units)
print(tens)
