def cube_root_of_squares_sum(first_value, second_value):
    return (first_value ** 2 + second_value ** 2) ** (1 / 3)

def fraction_part(numerator_first, numerator_second, denominator_first, denominator_second):
    numerator = cube_root_of_squares_sum(numerator_first, numerator_second)
    denominator = cube_root_of_squares_sum(denominator_first, denominator_second)
    return numerator / denominator

a = float(input("Введіть значення a: "))
b = float(input("Введіть значення b: "))
t = float(input("Введіть значення t: "))
u = float(input("Введіть значення u: "))

if (a == 0 and b == 0) or (a == 0 and u == 0):
    print("Обчислення неможливе: знаменник дорівнює нулю")
else:
    first_fraction = fraction_part(t, u, b, a)
    second_fraction = fraction_part(b, t, a, u)
    s_value = first_fraction - second_fraction
    print("Перший дріб  = %10.3f" % first_fraction)
    print("Другий дріб  = %10.3f" % second_fraction)
    print("Значення s   = %10.3f" % s_value)
