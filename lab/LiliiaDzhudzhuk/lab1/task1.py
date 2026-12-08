x_left = int(input("Введіть координату x1: "))
y_bottom = int(input("Введіть координату y1: "))
x_right = int(input("Введіть координату x2: "))
y_top = int(input("Введіть координату y2: "))

rectangle_width = abs(x_right - x_left)
rectangle_height = abs(y_top - y_bottom)

rectangle_perimeter = 2 * (rectangle_width + rectangle_height)
rectangle_area = rectangle_width * rectangle_height

print("Периметр прямокутника:", rectangle_perimeter)
print("Площа прямокутника:", rectangle_area)