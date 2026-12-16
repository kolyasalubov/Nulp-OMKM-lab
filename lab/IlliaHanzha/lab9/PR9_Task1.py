import math 

class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    def __str__(self):
        return f"Вектор ({self.x},{self.y},{self.z})"
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)
    def __iadd__(self, other):
        self.x += other.x
        self.y += other.y
        self.z += other.z
        return self
    def __mul__(self, other):
        return (self.x * other.x + self.y * other.y + self.z * other.z)
    def __abs__(self):
        return (math.sqrt((self.x**2)+(self.y**2)+(self.z**2)))
    def __invert__(self):
        return Vector (-self.x, -self.y, -self.z)


x_a = float(input("Введіть X для A: "))
y_a = float(input("Введіть Y для A: "))
z_a = float(input("Введіть Z для A: "))

a = Vector(x_a, y_a, z_a)

x_b = float(input("Введіть X для A: "))
y_b = float(input("Введіть Y для A: "))
z_b = float(input("Введіть Z для A: "))

b = Vector(x_b, y_b, z_b)

print("Вектор A:", a)
print("Вектор B:", b)
print("Сума векторів:", a + b)
print("Добуток векторів:", a * b)
print("Довжина A:", f"{abs(a):.2f}")
print("Протилежний A:", ~a)

a += b
print("Після додавання +=:", a)


