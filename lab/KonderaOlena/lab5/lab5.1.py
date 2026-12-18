energy = [
    12.5, 10.0, 8.5, 7.0, 6.5, 8.0,
    15.0, 22.5, 25.0, 28.0, 30.5, 29.0,
    27.5, 26.0, 28.5, 31.0, 33.5, 35.0,
    32.0, 28.0, 22.0, 18.5, 15.0, 13.0
]

total_energy = sum(energy)

print(f"Загальне споживання електроенергії за добу: {total_energy:.2f} кВт\n")

a = float(input("Введіть нижню межу a: "))
b = float(input("Введіть верхню межу b (b > a): "))

if b <= a:
    print("Помилка: b має бути більшим за a!")
else:
    print(f"\nГодини, коли споживання було від {a} до {b} кВт:")
    found = False

    for hour in range(24):
        if a <= energy[hour] <= b:
            print(f"- Година {hour}:00 - {hour+1}:00 ({energy[hour]} кВт)")
            found = True

    if not found:
        print("Заданому інтервалу не відповідає жодна година.")
