import csv
file_name = "real_estate.csv"

with open(file_name, "r", encoding="utf-8") as f:
    listings = list(csv.DictReader(f))

def print_table(rows):
    if not rows:
        print("No matching listings found.")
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


print("All available properties:")
print_table(listings)


print("\nSearch options:")
print("1 - By number of rooms and price range")
print("2 - By number of rooms and approximate area")
choice = input("Choose an option (1 or 2): ").strip()

if choice == "1":
    target_rooms = int(input("Number of rooms: "))
    min_price = float(input("Minimum price: "))
    max_price = float(input("Maximum price: "))

    results = [r for r in listings if int(r["rooms"]) == target_rooms and min_price <= float(r["price"]) <= max_price]
    print("\nSearch results:")
    print_table(results)

elif choice == "2":
    target_rooms = int(input("Number of rooms: "))
    area_type = (input("Search by 'total' or 'living' area? (total/living): ").strip().lower())

    target_area = float(input("Approximate area (m²): "))

    field = "living_area" if area_type == "living" else "total_area"
    min_area = target_area * 0.9
    max_area = target_area * 1.1

    results = [r for r in listings if int(r["rooms"]) == target_rooms and min_area <= float(r[field]) <= max_area]
    print("\nSearch results:")
    print_table(results)

else:
    print("Invalid choice.")
