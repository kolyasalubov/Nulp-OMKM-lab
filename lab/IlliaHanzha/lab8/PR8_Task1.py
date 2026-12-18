import math

u = float(input("Введіть число "))
v = float(input("Введіть число "))
x = float(input("Введіть число "))
y = float(input("Введіть число "))

d1 = v**2 - u**2
d2 = x**2 - y**2

def numerator(d1, d2):
    result = math.fabs(d1)**math.cos(d2)
    return result

def denominator(d1,d2):
    result = math.fabs(d2)**math.sin(d1)
    return result

if denominator == 0:
    print("Error")
    exit()
else:
    print(f"z = {numerator(d1,d2) / denominator(d1,d2):.2f}")