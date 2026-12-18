import math

x = float(input("Введіть х: "))
t = float(input("Введіть t: "))

p = x**2 * math.sin(t)
z = abs((x - t) / (x * t))

num = math.exp(math.sin(p)) - math.exp(math.cos(p))
dem = math.log(z, 3)

result = num / dem

print("Відповідь y =", result)