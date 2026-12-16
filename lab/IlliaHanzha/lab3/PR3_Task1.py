import math
print("Введіть значення для числових коофіцієнтів")

a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

FORMULA = b * b - 4 * c
print(f"Дискрімінант = {FORMULA}")

# ДЛЯ  а = 0
if a == 0 and FORMULA < 0:
    print ("x - будь яке число")
elif a == 0 and FORMULA > 0:
    x1 = (-b - (FORMULA)**0.5)/2
    x2 = (-b + (FORMULA)**0.5)/2
    print(f"x - будь-яке число, крім {x1} та {x2}")
elif a == 0 and FORMULA == 0:
    x = -b/2
    print (f"х - будь-яке число, крім {x}")

# ДЛЯ  а > 0 (знаменник має бути відємним)
if a > 0 and FORMULA < 0:
    print("Розв'язків немає")
elif a > 0 and FORMULA == 0:
    print("Розв'язків немає")
elif a > 0 and FORMULA > 0:
    x1 = (-b - (FORMULA)**0.5)/2
    x2 = (-b + (FORMULA)**0.5)/2
    print(f"х Є ({x1}; {x2})")

#ДЛЯ  а < 0 ( знаменник має бути додатним )
if a < 0 and FORMULA < 0:
    print("х - будь-яке число")
elif a < 0 and FORMULA == 0:
    x = -b/2
    print(f"x - будь-яке число крім {x} ")
elif a < 0 and FORMULA > 0:
    x1 = (-b - (FORMULA)**0.5)/2
    x2 = (-b + (FORMULA)**0.5)/2
    print(f"х — будь-яке число, крім [{x1}; {x2}]")

