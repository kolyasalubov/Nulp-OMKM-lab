import csv
import os

FILENAME = "payments.csv"
FIELDS = ["Payer surname", "Payer address", "Service type", "Payment date", "Amount"]


def input_record():
    """Read one record from the console and return it as a dictionary."""
    record = {}
    for field in FIELDS:
        while True:
            value = input(f"{field}: ").strip()
            if not value:
                print("  The field cannot be empty!")
                continue
            if field == "Amount":
                try:
                    value = f"{float(value.replace(',', '.')):.2f}"
                except ValueError:
                    print("  The amount must be a number!")
                    continue
            record[field] = value
            break
    return record


def append_record(record):
    """Append a dictionary to the csv file (header is written only for a new file)."""
    need_header = not os.path.exists(FILENAME) or os.path.getsize(FILENAME) == 0
    with open(FILENAME, "a", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if need_header:
            writer.writeheader()
        writer.writerow(record)


def print_table():
    """Read the csv file and print all its data as a table."""
    with open(FILENAME, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    if not rows:
        print("The file is empty.")
        return

    widths = {
        field: max(len(field), max(len(row[field]) for row in rows))
        for field in FIELDS
    }
    line = "+" + "+".join("-" * (widths[f] + 2) for f in FIELDS) + "+"

    print(line)
    print("|" + "|".join(f" {f:^{widths[f]}} " for f in FIELDS) + "|")
    print(line)
    for row in rows:
        print("|" + "|".join(f" {row[f]:<{widths[f]}} " for f in FIELDS) + "|")
    print(line)
    print(f"Total records: {len(rows)}")


def main():
    print("Utility payments data entry")
    while True:
        print("\n--- New record ---")
        append_record(input_record())
        answer = input("Add another record? (y/n): ").strip().lower()
        if answer not in ("y", "yes"):
            break

    print("\nFile contents:")
    print_table()


if __name__ == "__main__":
    main()