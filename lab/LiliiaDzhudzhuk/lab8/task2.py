import array

def input_array(name: str) -> array.array:
    """Функція для заповнення масивів користувачем."""
    array_name = array.array('d')
    input_data = input(
        f"Введіть 20 чисел для масиву {name}, "
        "розділених пробілом: "
    ).split(" ")
    if len(input_data) != 20:
        print("Введено не 20 чисел.")
        exit()
    else:
        for item in input_data:
            array_name.append(float(item))
    return array_name

def element_squares_difference(array_name: array.array) -> float:
    """
    Функція для обчислення різниці квадратів максимального
    та мінімального елементів у масивах.
    """
    max_element = max(array_name)
    min_element = min(array_name)
    return max_element ** 2 - min_element ** 2

array_X = input_array('X')
array_Y = input_array('Y')          
array_W = input_array('W')

print("\nМасив X:", list(array_X))
print("Масив Y:", list(array_Y))
print("Масив W:", list(array_W))

print("\nРізниця квадратів максимального та мінімального елеметів у масиві X:",
      element_squares_difference(array_X))
print("Різниця квадратів максимального та мінімального елеметів у масиві Y:",
      element_squares_difference(array_Y))
print("Різниця квадратів максимального та мінімального елеметів у масиві W:",
      element_squares_difference(array_W))