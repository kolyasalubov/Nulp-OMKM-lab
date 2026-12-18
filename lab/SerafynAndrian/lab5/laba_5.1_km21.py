gas = [12.5, 14.0, 11.2, 13.8, 15.1, 10.4, 9.8, 12.0, 13.3, 14.7,
       11.9, 10.4, 12.8, 15.6, 13.1, 9.8, 11.5, 12.2, 14.4, 13.9,
       10.7, 12.6, 15.6, 11.3, 12.9, 13.5, 14.1, 10.9, 12.4, 13.0]

total = 0.0
min_gas = gas[0] 
max_gas = gas[0]
for x in gas:
    total += x
    if x < min_gas:
        min_gas = x
    if x > max_gas:
        max_gas = x

min_days = []
max_days = []
for i in range(len(gas)):
    if gas[i] == min_gas:
        min_days.append(i + 1)
    if gas[i] == max_gas:
        max_days.append(i + 1)

print("Масив:", gas)
print(f"Загальна витрата газу за місяць: {total:.2f} м³")
print(f"Найменша витрата: {min_gas} м³, дні: {min_days}")
print(f"Найбільша витрата: {max_gas} м³, дні: {max_days}")