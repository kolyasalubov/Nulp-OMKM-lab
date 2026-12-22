import csv
import os

FILENAME = "tours.csv"
FIELDS = ["client", "tour_name", "days", "price", "paid"]


def input_tour():
    client = input("Прізвище та ім'я клієнта: ").strip()
    tour_name = input("Назва туру: ").strip()
    days = int(input("Тривалість туру (днів): "))
    price = float(input("Вартість туру (грн): "))
    paid_raw = input("Оплачено (так/ні): ").strip().lower()
    paid = "так" if paid_raw in ("так", "yes", "y", "1", "+") else "ні"

    tour = {
        "client": client,
        "tour_name": tour_name,
        "days": days,
        "price": price,
        "paid": paid,
    }
    return tour


def create_file(filename):
    tours = []
    more = 1
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        while more != 0:
            tours.append(input_tour())
            print("Додати ще один запис?")
            print("1 - так")
            print("0 - зберегти і завершити")
            more = int(input(">>> "))
        writer.writerows(tours)
    print("Новий файл створено та збережено.")


def append_tour(filename, tour):
    file_exists = os.path.exists(filename) and os.path.getsize(filename) > 0
    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerow(tour)
    print("Запис додано у файл.")


def show_table(filename):
    if not os.path.exists(filename):
        print("Файл ще не створено.")
        return

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    if not rows:
        print("Файл порожній.")
        return

    print("\n" + "-" * 86)
    print(f"{'Клієнт':<22} | {'Назва туру':<22} | {'Днів':<5} | {'Ціна':<12} | {'Оплата':<6}")
    print("-" * 86)
    for row in rows:
        print(
            f"{row['client']:<22} | "
            f"{row['tour_name']:<22} | "
            f"{row['days']:<5} | "
            f"{float(row['price']):<12.2f} | "
            f"{row['paid']:<6}"
        )
    print("-" * 86 + "\n")


choice = -1
while choice != 0:
    print("Оберіть дію:")
    print("1 - створити/перезаписати файл з турами")
    print("2 - дописати новий запис у файл")
    print("3 - вивести всі дані у вигляді таблиці")
    print("0 - вихід")
    choice = int(input(">>> "))

    if choice == 1:
        create_file(FILENAME)
    elif choice == 2:
        append_tour(FILENAME, input_tour())
    elif choice == 3:
        show_table(FILENAME)
    elif choice == 0:
        print("Роботу завершено.")
    else:
        print("Невірний пункт меню.")
