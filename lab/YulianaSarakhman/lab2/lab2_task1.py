import math

x = float(input("Enter the value of x: "))
t = float(input("Enter the value of t: "))

u = math.sin(t) + math.cos(t)
v = math.sin(t) + x
try:
    z = abs(v**2*t - u**2*t)**(2*x + 3)
    print(f"z = {z:.2f}")
except OverflowError:
    print("Result too large")





