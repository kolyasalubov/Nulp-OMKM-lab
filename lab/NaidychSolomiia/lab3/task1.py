import math

print("Enter the coefficients of the inequality (x - a)(x^2 + bx + c) < 0")
coef_a = float(input("Enter the value of a: "))
coef_b = float(input("Enter the value of b: "))
coef_c = float(input("Enter the value of c: "))

discriminant = coef_b * coef_b - 4 * coef_c

if discriminant < 0:
    print("x ∈ (-inf; %8.3f)" % coef_a)
elif discriminant == 0:
    double_root = -coef_b / 2
    if coef_a > double_root:
        print("x ∈ (-inf; %8.3f) U (%8.3f; %8.3f)" % (double_root, double_root, coef_a))
    else:
        print("x ∈ (-inf; %8.3f)" % coef_a)
else:
    root_small = (-coef_b - math.sqrt(discriminant)) / 2
    root_large = (-coef_b + math.sqrt(discriminant)) / 2
    if coef_a < root_small:
        print("x ∈ (-inf; %8.3f) U (%8.3f; %8.3f)" % (coef_a, root_small, root_large))
    elif coef_a == root_small:
        print("x ∈ (-inf; %8.3f) U (%8.3f; %8.3f)" % (root_small, root_small, root_large))
    elif coef_a < root_large:
        print("x ∈ (-inf; %8.3f) U (%8.3f; %8.3f)" % (root_small, coef_a, root_large))
    elif coef_a == root_large:
        print("x ∈ (-inf; %8.3f)" % root_small)
    else:
        print("x ∈ (-inf; %8.3f) U (%8.3f; %8.3f)" % (root_small, root_large, coef_a))
