import csv
import os
from collections import defaultdict

FILENAME = "payments.csv"
FIELDS = ["Payer surname", "Payer address", "Service type", "Payment date", "Amount"]


def load_data():
    """Read the csv file and return a list of dictionaries."""
    if not os.path.exists(FILENAME):
        print(f"File {FILENAME} not found. Please run the program from task 1 first.")
        return []
    with open(FILENAME, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def print_table(rows, headers):
    """Print a list of dictionaries as a table with automatic column widths."""
    if not rows:
        print("No data found.")
        return

    widths = {
        h: max(len(h), max(len(str(row[h])) for row in rows))
        for h in headers
    }
    line = "+" + "+".join("-" * (widths[h] + 2) for h in headers) + "+"

    print(line)
    print("|" + "|".join(f" {h:^{widths[h]}} " for h in headers) + "|")
    print(line)
    for row in rows:
        print("|" + "|".join(f" {str(row[h]):<{widths[h]}} " for h in headers) + "|")
    print(line)


def search_by_address(rows):
    """Print all payments made for the given address."""
    address = input("Enter the address (full or partial): ").strip().lower()
    if not address:
        print("No address entered.")
        return

    found = [r for r in rows if address in r["Payer address"].lower()]
    if not found:
        print("No payments found for this address.")
        return

    print(f"\nPayments for address \"{address}\":")
    print_table(found, FIELDS)

    total = sum(float(r["Amount"]) for r in found)
    print(f"Records found: {len(found)}, total amount: {total:.2f}")


def summary_by_service(rows):
    """Print a summary table with the total amount paid for each service type."""
    totals = defaultdict(float)
    for r in rows:
        totals[r["Service type"]] += float(r["Amount"])

    summary = [
        {"Service type": service, "Total paid": f"{total:.2f}"}
        for service, total in sorted(totals.items())
    ]

    print("\nSummary by service type:")
    print_table(summary, ["Service type", "Total paid"])
    print(f"Grand total: {sum(totals.values()):.2f}")


def main():
    rows = load_data()
    if not rows:
        return

    print("File contents:")
    print_table(rows, FIELDS)
    print(f"Total records: {len(rows)}")

    while True:
        print("\nChoose a search criterion:")
        print("1 - Payments for a given address")
        print("2 - Summary by service type")
        print("0 - Exit")
        choice = input("Your choice: ").strip()

        if choice == "1":
            search_by_address(rows)
        elif choice == "2":
            summary_by_service(rows)
        elif choice == "0":
            print("Program finished.")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()