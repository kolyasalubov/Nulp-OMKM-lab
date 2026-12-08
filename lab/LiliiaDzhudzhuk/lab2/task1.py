import math

variable_x = float(input("Введіть значення x > 1: "))

if variable_x <= 1:
    print("Значення x не є більше ніж 1.")
else:
    t = float(input("Введіть значення t: "))

    p = (variable_x ** 3) + 3 * (variable_x ** 2) + 18
    v = math.sin(t) + variable_x
    y = (v ** math.sin(p) - v ** math.cos(p)) / math.e ** t
    
    print("Значення y=", y)