import math

incomes = list(map(float, input("Введіть прибутки за 12 місяців через пробіл: ").split()))

if len(incomes) != 12:
    print(f"Error: потрібно ввести 12 чисел, а ви ввели {len(incomes)}")
    exit()

months = ["Січень","Лютий","Березень","Квітень","Травень",
          "Червень","Липень","Серпень","Вересень","Жовтень",
          "Листопад","Грудень"]

profit = 0
loss = 0
nothing = 0
best_profit = incomes[0]
best_month = 1

for n in incomes:
    if n > 0:
        profit += 1
    elif n < 0:
        loss += 1
    else:
        nothing += 1

for month, value in enumerate (incomes, start=1):
    if value > best_profit:
        best_profit = value
        best_month = month

print(f"К-сть прибуткових місяців: {profit}")
print(f"К-сть збиткових місяців: {loss}")
print(f"Найкращий місяць: {months[best_month - 1]} з прибутком {best_profit}")
