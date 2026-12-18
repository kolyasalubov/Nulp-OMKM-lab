import math

x = float(input("Enter the value of x: "))
a = float(input("Enter the value of a: "))
if x > a:
    y = x * ((x - a) ** (1 / 3))
    print(f"y = {y}")
elif x == a:
    y = x * math.sin(a * x)
    print(f"y = {y}")
else:
    try:
        y = math.exp(-x) * math.cos(a * x)
        print(f"y = {y}")
    except OverflowError:
        print("Sorry, overflow error")



