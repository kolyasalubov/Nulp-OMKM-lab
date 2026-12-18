class Matrix3x3:
    def __init__(self, m=None):
        if m is None:
            self.m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        else:
            self.m = m

    # Функції для доступу до елементів
    def get_el(self, i, j):
        return self.m[i][j]

    def set_el(self, i, j, val):
        self.m[i][j] = val 

    # Виведення матриці
    def __str__(self):
        s = ""
        for r in self.m:
            s += str([round(x, 2) for x in r]) + "\n"
        return s

    # Додавання (+)
    def __add__(self, other):
        res = Matrix3x3()
        for i in range(3):
            for j in range(3):
                res.m[i][j] = self.m[i][j] + other.m[i][j]
        return res

    # Віднімання (-)
    def __sub__(self, other):
        res = Matrix3x3()
        for i in range(3):
            for j in range(3):
                res.m[i][j] = self.m[i][j] - other.m[i][j]
        return res

    # Добуток матриць (A * B)
    def __mul__(self, other):
        res = Matrix3x3()
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    res.m[i][j] += self.m[i][k] * other.m[k][j]
        return res

    # Множення матриці на число зліва (число * A)
    def __rmul__(self, k):
        res = Matrix3x3()
        for i in range(3):
            for j in range(3):
                res.m[i][j] = k * self.m[i][j]
        return res

    # Обернена матриця (~A)
    def __invert__(self):
        a = self.m
        det = (a[0][0] * (a[1][1]*a[2][2] - a[1][2]*a[2][1]) -
               a[0][1] * (a[1][0]*a[2][2] - a[1][2]*a[2][0]) +
               a[0][2] * (a[1][0]*a[2][1] - a[1][1]*a[2][0]))
        if det == 0:
            print("Оберненої матриці не існує!")
            return Matrix3x3()

        inv = [
            [(a[1][1]*a[2][2] - a[1][2]*a[2][1])/det, -(a[0][1]*a[2][2] - a[0][2]*a[2][1])/det,  (a[0][1]*a[1][2] - a[0][2]*a[1][1])/det],
            [-(a[1][0]*a[2][2] - a[1][2]*a[2][0])/det, (a[0][0]*a[2][2] - a[0][2]*a[2][0])/det, -(a[0][0]*a[1][2] - a[0][2]*a[1][0])/det],
            [(a[1][0]*a[2][1] - a[1][1]*a[2][0])/det, -(a[0][0]*a[2][1] - a[0][1]*a[2][0])/det,  (a[0][0]*a[1][1] - a[0][1]*a[1][0])/det]
        ]
        return Matrix3x3(inv)


# Введення матриці
def read_matrix(name):
    print(f"Введіть матрицю {name} (3 рядки по 3 числа):")
    m = []
    for i in range(3):
        m.append([float(x) for x in input().split()])
    return Matrix3x3(m)


# --- Основна програма ---
A = read_matrix("A")
B = read_matrix("B")

print("\n1: A + B\n2: A - B\n3: A * B\n4: k * A\n5: ~A")
op = input("Оберіть операцію: ")

if op == "1":
    print(A + B)
elif op == "2":
    print(A - B)
elif op == "3":
    print(A * B)
elif op == "4":
    k = float(input("Введіть число k: "))
    print(k * A)
elif op == "5":
    print(~A)