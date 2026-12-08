import math

variable_x = float(input("Введіть значення x: "))
parameter_a = float(input("Введіть значення параметра a: "))

if parameter_a == 0:
    print("Ділити на 0 не можна.")
else:
    if variable_x == 8 or variable_x == 10:
        result_y = (parameter_a * math.log10(variable_x) 
                    + abs(variable_x) ** (1/3))
    elif 8 < variable_x < 12:
        result_y = (2 * parameter_a * math.cos(variable_x) 
                    + 3 * (variable_x ** 2))       
    else:
        result_y = (variable_x + parameter_a) / parameter_a
    print("Значення y =", result_y)