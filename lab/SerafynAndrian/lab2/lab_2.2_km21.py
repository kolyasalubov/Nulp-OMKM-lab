import math

x = float(input("Введіть х: "))
a = float(input("Введіть а: "))
b = float(input("Введіть b: "))

if x < 2.8:
    result = (a + b) / (math.exp(x) + math.cos(x))
elif x <= 6:
    result = (a + b) / (x + 1)
else:
    result = math.exp(-x) * math.cos(a * x)

print("Відповідь y =", result)