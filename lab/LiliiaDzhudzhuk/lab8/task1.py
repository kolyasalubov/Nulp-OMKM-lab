import math

def f(u: float, v: float) -> float:
    """Обчислює однотипну частину виразу: u * cos(v * variable_t)."""
    result = u * math.cos(v * variable_t)
    return result

variable_x = float(input('Введіть значення x: '))
variable_y = float(input('Введіть значення y: '))
variable_alpha = float(input('Введіть значення alpha: '))
variable_beta = float(input('Введіть значення beta: '))
variable_t = float(input('Введіть значення t: '))

if f(variable_y, variable_beta) - f(variable_x, variable_alpha) == 0:
    print('Ділити на 0 не можна.')
else:
    value_p = ((abs(f(variable_x, variable_alpha) - 
                    f(variable_y, variable_beta))) ** 0.5 
                    / (abs(f(variable_y, variable_beta) 
                           - f(variable_x, variable_alpha))) ** 0.5)

    print(f'Значення p дорівнює {value_p}.')