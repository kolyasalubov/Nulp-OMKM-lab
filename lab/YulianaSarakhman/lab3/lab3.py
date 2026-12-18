import math

a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
c = int(input("Enter the value of c: "))


D = b**2 - 4 * c

if a == 0:
    print("No solution: the numerator equals 0")
elif a > 0:
    if D < 0:
        print("Result: x ∈ (-∞, +∞)")
    elif D == 0:
        x0 = -b / 2
        print(f"Result: x ∈ (-∞, {x0:.1f}) ∪ ({x0:.1f}, +∞)")
    else:
        sqrt_D = math.sqrt(D)
        x1 = (-b - sqrt_D) / 2
        x2 = (-b + sqrt_D) / 2
        print(f"Result: x ∈ (-∞, {x1:.1f}) ∪ ({x2:.1f}, +∞)")

else:
    if D <= 0:
        print("No solution")
    else:
        sqrt_D = math.sqrt(D)
        x1 = (-b - sqrt_D) / 2
        x2 = (-b + sqrt_D) / 2
        print(f"Solution: x ∈ ({x1:.1f}, {x2:.1f})")
