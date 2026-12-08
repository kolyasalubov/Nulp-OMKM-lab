import math

x = float(input("Enter the value of x: "))
y = float(input("Enter the value of y: "))

if x > 1 and y > 1:
    print("\nCalculations:")

    try:
        p = y**x + x**y
        print("1) p = y^x + x^y =", p)

        q = math.log(x) + abs(1 / math.tan(y))
        print("2) q = ln(x) + |ctg(y)| =", q)

        z = math.cos(p**(q + 2) + 2 * p * q**p)
        print(f"3) z = cos(p^(q + 2) + 2*p*q^p) = {z}")

    except OverflowError:
        print("Неможливо обчислити")
else:
    print("Please enter x and y greater than 1!")



    