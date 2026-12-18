import random


def create_random_matrix(
    rows_count: int, columns_count: int, lowest: int, highest: int
) -> list[list[int]]:
    matrix = []
    for _ in range(rows_count):
        matrix_row = []
        for _ in range(columns_count):
            matrix_row.append(random.randint(lowest, highest))
        matrix.append(matrix_row)
    return matrix


def swap_first_with_max_in_each_row(matrix: list[list[int]]) -> list[list[int]]:
    matrix_after_swap = [matrix_row.copy() for matrix_row in matrix]
    for matrix_row in matrix_after_swap:
        index_of_max = matrix_row.index(max(matrix_row))
        matrix_row[0], matrix_row[index_of_max] = matrix_row[index_of_max], matrix_row[0]
    return matrix_after_swap


def print_matrix(matrix: list[list[int]], title: str) -> None:
    print(title)
    for matrix_row in matrix:
        for number in matrix_row:
            print(f"{number:4d}", end="")
        print()
    print()


original_matrix = create_random_matrix(6, 6, -9, 9)
matrix_after_swap = swap_first_with_max_in_each_row(original_matrix)

print_matrix(original_matrix, "Вихідна матриця A:")
print_matrix(
    matrix_after_swap,
    "Матриця після перестановки першого та максимального елементів:",
)