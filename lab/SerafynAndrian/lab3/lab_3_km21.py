import math

def solve_inequality(coef_a, coef_b, coef_c):
    if coef_a == 0:
        if coef_b > 0:
            return "x >= " + str(-coef_c / coef_b)
        elif coef_b < 0:
            return "x <= " + str(-coef_c / coef_b)
        else:
            if coef_c >= 0:
                return "any x"
            else:
                return "no solutions"

    discriminant = coef_b * coef_b + 4 * coef_a * coef_c

    if coef_a > 0:
        if discriminant < 0:
            return "no solutions"
        elif discriminant == 0:
            return "x = " + str(coef_b / (2 * coef_a))
        else:
            root_1 = (coef_b - math.sqrt(discriminant)) / (2 * coef_a)
            root_2 = (coef_b + math.sqrt(discriminant)) / (2 * coef_a)
            left_root = min(root_1, root_2)
            right_root = max(root_1, root_2)
            return "x from " + str(left_root) + " to " + str(right_root)
    else:
        if discriminant <= 0:
            return "any x"
        else:
            root_1 = (coef_b - math.sqrt(discriminant)) / (2 * coef_a)
            root_2 = (coef_b + math.sqrt(discriminant)) / (2 * coef_a)
            left_root = min(root_1, root_2)
            right_root = max(root_1, root_2)
            return "x <= " + str(left_root) + " or x >= " + str(right_root)


coef_a = float(input("Enter a: "))
coef_b = float(input("Enter b: "))
coef_c = float(input("Enter c: "))

print(solve_inequality(coef_a, coef_b, coef_c))