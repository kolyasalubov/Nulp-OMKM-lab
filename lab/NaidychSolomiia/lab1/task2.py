lenght = int(input("Please enter lenght in millimeters: "))
lenght_meters = lenght // 1000
lenght_centimeters = (lenght // 10) % 100
lenght_millimeters = lenght % 10
print(f"Result: {lenght_meters}m {lenght_centimeters}cm {lenght_millimeters}mm")