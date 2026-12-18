import math

x = float(input("Enter the value of x: "))
epsilon = 0.00001

total = 0.0
k = 0
try:
    while True:
        term = 0.25 * ((-1) ** k) * ((3 ** (2 * k) + 3) / math.factorial(2 * k)) * (x ** (2 * k))
        if abs(term) < epsilon:
            break

        total += term
        k += 1
    print(f"Approximation: {total:.7f}")
    print(f"math.cos({x})**3: {math.cos(x) ** 3:.7f}")
    print(f"Number of terms used: {k}")
    print(f"Absolute difference: {abs(total - math.cos(x) ** 3):.8f}")

except OverflowError:
    print("Overflow error")
