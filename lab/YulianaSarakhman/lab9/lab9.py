class Matrix:
    def __init__(self, rows):
        self.rows = rows

    def get_elem(self, i, j):
        return self.rows[i][j]

    def __add__(self, other):
        new_rows = [[self.rows[i][j] + other.rows[i][j] for j in range(4)] for i in range(4)]
        return Matrix(new_rows)

    def __sub__(self, other):
        new_rows = [[self.rows[i][j] - other.rows[i][j] for j in range(4)] for i in range(4)]
        return Matrix(new_rows)

    def __mul__(self, other):
        new_rows = [[self.rows[i][j] * other.rows[i][j] for j in range(4)] for i in range(4)]
        return Matrix(new_rows)

    def __truediv__(self, other):
        new_rows = [[self.rows[i][j] / other.rows[i][j] for j in range(4)] for i in range(4)]
        return Matrix(new_rows)

    def __invert__(self):
        new_rows = [[self.rows[j][i] for j in range(4)] for i in range(4)]
        return Matrix(new_rows)

    def __str__(self):
        output = ""
        for row in self.rows:
            output += str(row) + "\n"
        return output


def read_matrix(name):
    print(f"Enter matrix {name} (4 rows of 4 numbers separated by spaces):")
    array = []
    for i in range(4):
        row = list(map(float, input().split()))
        array.append(row)
    return Matrix(array)


a = read_matrix("A")
b = read_matrix("B")

while True:
    print("Matrix A:\n" + str(a))
    print("Matrix B:\n" + str(b))
    print(
          " 1: A + B\n "
          "2: A - B\n "
          "3: A * B\n "
          "4: A / B\n "
          "5: ~A\n "
          "0: Exit\n"
    )

    choice = input("Your choice: ")

    if choice == "0":
        break
    elif choice == "1":
        print("\nResult:\n", a + b)
    elif choice == "2":
        print("\nResult:\n", a - b)
    elif choice == "3":
        print("\nResult:\n", a * b)
    elif choice == "4":
        print("\nResult:\n", a / b)
    elif choice == "5":
        print("\nTransposed A:\n", ~a)