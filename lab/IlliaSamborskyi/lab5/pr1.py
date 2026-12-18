profit_values = []
print("Введіть значення прибутку за 12 місяців:")
for month_index in range(1, 13):
    monthly_profit = float(input("Місяць %2d: " % month_index))
    profit_values.append(monthly_profit)

total_profit = 0.0
for monthly_profit in profit_values:
    total_profit += monthly_profit
average_profit = total_profit / 12

print("\nМісяці зі збитками:")
found_loss = False
for month_index in range(12):
    if profit_values[month_index] < 0:
        print("  Місяць %d: %.2f" % (month_index + 1, profit_values[month_index]))
        found_loss = True
if not found_loss:
    print("  Збитків не було")

print("Середньомісячний прибуток: %.2f" % average_profit)