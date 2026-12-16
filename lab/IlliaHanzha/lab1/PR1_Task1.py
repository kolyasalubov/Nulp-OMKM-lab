radius1 = input("Введіть число ")
radius2 = input("Введіть число яке буде більшим за попереднє ")
PI = 3.14


AREA1 = PI * int(radius1) ** 2
print("Площа першого кола", AREA1)

AREA2 = PI * int(radius2) ** 2
print("Площа другого кола", AREA2)

AREA3 = AREA1 - AREA2
print (f"Площа кільця: {AREA3}")
