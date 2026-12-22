import csv
import os

FILENAME = "tours.csv"


def load_tours(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def print_tours_table(rows):
    if not rows:
        print("Файл порожній або не знайдений.")
        return

    print("\nУСІ ЗАПИСИ У ФАЙЛІ:")
    print("-" * 86)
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


def search_by_tour(rows, tour_query):
    target = tour_query.strip().lower()

    bought_clients = []
    unpaid_clients = []
    total_revenue = 0.0

    for row in rows:
        name_match = target in row["tour_name"].strip().lower()
        if not name_match:
            continue

        price = float(row["price"])
        paid_status = row["paid"].strip().lower()

        if paid_status in ("так", "yes", "y", "1", "+"):
            bought_clients.append((row["client"], price))
            total_revenue += price
        else:
            unpaid_clients.append((row["client"], price))

    print(f"\nРезультати пошуку за туром: «{tour_query}»")
    print("-" * 60)

    print(f"Придбали (оплатили) тур — {len(bought_clients)} клієнт(ів):")
    if bought_clients:
        for client, price in bought_clients:
            print(f"  - {client} ({price:.2f} грн)")
    else:
        print("  немає")

    print(f"Загальна сума виручки від оплачених турів: {total_revenue:.2f} грн")
    print("-" * 60)

    print(f"Замовили тур, але НЕ оплатили — {len(unpaid_clients)} клієнт(ів):")
    if unpaid_clients:
        for client, price in unpaid_clients:
            print(f"  - {client} ({price:.2f} грн)")
    else:
        print("  немає")
    print("-" * 60 + "\n")


# Основна програма
all_tours = load_tours(FILENAME)
print_tours_table(all_tours)

while True:
    query = input("Введіть назву туру для пошуку (або Enter для виходу): ").strip()
    if query == "":
        break
    search_by_tour(all_tours, query)
