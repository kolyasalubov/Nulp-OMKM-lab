length_parallelepiped = float(input("Set length of parallelepiped: "))
width_parallelepiped = float(input("Set width of parallelepiped: "))
height_parallelepiped = float(input("Set height of parallelepiped: "))

volume = length_parallelepiped * width_parallelepiped * height_parallelepiped
surface_area = 2 * (length_parallelepiped * width_parallelepiped + width_parallelepiped * height_parallelepiped + length_parallelepiped * height_parallelepiped)

print("Volume of parallelepiped:", volume)
print("Surface area:", surface_area)
