matrix_dimension = 6

initial_matrix = [
    [1,  2,  3,  4,  5,  6],
    [7,  8,  9,  10, 11, 12],
    [13, 14, 15, 16, 17, 18],
    [19, 20, 21, 22, 23, 24],
    [25, 26, 27, 28, 29, 30],
    [31, 32, 33, 34, 35, 36]
]

choice = input("Would you like to enter your own matrix?(yes/no)  ")

if choice.lower() == "yes":
    initial_matrix = []
    print("Enter 6 rows of 6 natural numbers (separated by spaces):")

    for i in range(matrix_dimension):
        row = list(map(int, input(f"Row {i + 1}: ").split()))
        initial_matrix.append(row)


print("\nInitial matrix:")
for row in initial_matrix:
    print(*row)

rotated_matrix = [[initial_matrix[matrix_dimension - 1 - j][i] for j in range(matrix_dimension)] for i in range(matrix_dimension)]

print("\nRotated matrix:")
for row in rotated_matrix:
    print(*row)
