import math
print("Введіть коефіцієнти нерівності:")
a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
c = float(input("Введіть c: "))

d = b * b + 4 * a * c

if a > 0:
    if d > 0:
        x1 = (b - math.sqrt(d)) / (2 * a)
        x2 = (b + math.sqrt(d)) / (2 * a) 
        print("x Є (-inf; %.2f) U (%.2f; +inf)" % (x1, x2))
    elif d == 0:
        x = b / (2 * a)
        print("x Є (-inf; %.2f) U (%.2f; +inf)" % (x, x))
    else:
        print("x Є (-inf; +inf)")

elif a < 0:
    if d > 0:
        x1 = (b - math.sqrt(d)) / (2 * a)
        x2 = (b + math.sqrt(d)) / (2 * a) 
        print("x Є (%.2f; %.2f)" % (x2, x1)) 
    else:
        print("Нерівність не має розвʼязків.")

else:
    if b > 0:
        x = - c / b
        print("x Є (-inf; %.2f)" % x)  
    elif b < 0:
        x = - c / b
        print("x Є (%.2f; +inf)" % x)
    else:
        if c < 0:
            print("x Є (-inf; +inf)")
        else:
            print("Нерівність не має розвʼязків.")