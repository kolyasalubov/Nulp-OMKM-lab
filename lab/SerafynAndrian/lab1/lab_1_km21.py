speed_car_1 = float(input("введіть швидкість 1 авто "))
speed_car_2 = float(input("введіть швидкість 2 авто "))
time_in_road = float(input("введіть час їзди "))
start_distance_between_cars = float(input("введіть стартову відстань між машинами "))

final_distance_between_cars = start_distance_between_cars + abs((speed_car_1 - speed_car_2) * time_in_road)

print("відстань між машинами становить", final_distance_between_cars)