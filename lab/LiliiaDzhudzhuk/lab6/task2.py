import random

matrix_to_transform = []
choice_for_user = input("Бажаєте ввести масив самостійно? (так/ні) ")
if choice_for_user == "так":
    input_data = input("Введіть 25 чисел, розділених комою: ").split(",")
    if len(input_data) != 25:
        print("Введено не 25 чисел.")
        exit()
    else:
        input_numbers = []
        for x in input_data:
            input_numbers.append(int(x))

        for i in range(0, 25, 5):
            row = input_numbers[i : i + 5]
            matrix_to_transform.append(row)
else:
    for i in range(5):
        row = []

        for j in range(5):
            row.append(random.randint(1, 99))
        
        matrix_to_transform.append(row)

print("Початкова матриця:")
for row in matrix_to_transform:
    print(row)

for i in range(5):
    for j in range(5 - i):
        (
            matrix_to_transform[i][j], matrix_to_transform[4 - j][4 - i],
        ) =  (
            matrix_to_transform[4 - j][4 - i], matrix_to_transform[i][j],
        )

print("\nПеретворена матриця:")
for row in matrix_to_transform:
    print(row)