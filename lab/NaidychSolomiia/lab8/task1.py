import math


def fifth_root(value):
    if value < 0:
        return -((-value) ** (1 / 5))
    return value ** (1 / 5)


def calculate_numerator(x, y, alpha, beta, t):
    radicand = x * math.sin(alpha * t) + y * math.sin(beta * t)
    return fifth_root(radicand)


def calculate_denominator(x, y, alpha, beta, t):
    radicand = y * math.sin(beta * t) - x * math.sin(alpha * t)
    return fifth_root(radicand)


def calculate_z(numerator, denominator):
    if denominator == 0:
        raise ZeroDivisionError("Denominator is equal to 0")
    return numerator / denominator


def main():
    x = float(input("Enter x: "))
    y = float(input("Enter y: "))
    alpha = float(input("Enter alpha: "))
    beta = float(input("Enter beta: "))
    t = float(input("Enter t: "))

    numerator = calculate_numerator(x, y, alpha, beta, t)
    denominator = calculate_denominator(x, y, alpha, beta, t)

    print(f"Numerator   = {numerator:.4f}")
    print(f"Denominator = {denominator:.4f}")

    try:
        z = calculate_z(numerator, denominator)
        print(f"z = {z:.4f}")
    except ZeroDivisionError as error:
        print("Error:", error)


main()