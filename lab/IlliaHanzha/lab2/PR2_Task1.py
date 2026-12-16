import math

t = float(input("Введіть число t: "))
z = float(input("Введіть координату z: "))

u = math.sin(t) + math.cos(t)
v = math.fabs(math.sin(t))**math.cos(t)
y= math.fabs(v**2-u**2)**(2*z+3)

print("Результат u =", u)
print("Результат v =", v)
print("Результат y =", y)