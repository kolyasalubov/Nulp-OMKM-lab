import math


def create_array(n=12):
    p = float(input("p = "))
    x = float(input("x = "))
    return [math.sin(p) + 3 * x * math.sin(k) for k in range(1, n + 1)]


def print_array(name, arr):
    print(name + ":")
    for i, value in enumerate(arr, 1):
        print(f"{name}[{i}] = {value:.4f}")


def sum_negative(arr):
    s = 0
    for value in arr:
        if value < 0:
            s += value
    return s


def main():
    arrays = {}
    for name in ("A", "B", "C"):
        print(f"Масив {name}")
        arrays[name] = create_array()

    for name, arr in arrays.items():
        print_array(name, arr)
        print(f"Сума від'ємних елементів {name} = {sum_negative(arr):.4f}")


main()