import csv
import os

file_name = "real_estate.csv"
fields = [
    "address",
    "rooms",
    "living_area",
    "total_area",
    "floor",
    "price",
    "phone",
]

def print_table(rows):
    if not rows:
        print("The file is empty.")
        return
    print("-" * 95)
    print(
        f"{'Address':<20} | {'Rooms':<5} | {'Living':<7} | {'Total':<7} | {'Floor':<5} | {'Price':<10} | {'Phone':<15}"
    )
    print("-" * 95)
    for r in rows:
        print(
            f"{r['address']:<20} | {r['rooms']:<5} | {r['living_area']:<7} | {r['total_area']:<7} | {r['floor']:<5} | {r['price']:<10} | {r['phone']:<15}"
        )
    print("-" * 95)

mode = input("Create a NEW file (w) or ADD to existing (a)? [w/a]: ").strip().lower()
if mode not in ("w", "a"):
    mode = "a"

file_exists = os.path.exists(file_name)

with open(file_name, mode, newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)

    if mode == "w" or not file_exists:
        writer.writeheader()

    count = int(input("How many listings do you want to add? "))
    for i in range(count):
        print(f"\nListing #{i + 1}")
        record = {
            "address": input("Address: "),
            "rooms": int(input("Number of rooms: ")),
            "living_area": float(input("Living area (m²): ")),
            "total_area": float(input("Total area (m²): ")),
            "floor": int(input("Floor: ")),
            "price": float(input("Price: ")),
            "phone": input("Owner's phone: "),
        }
        writer.writerow(record)

print("\nAll listings in the file:")

with open(file_name, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    print_table(list(reader))


