athletes = {}

n = int(input('Скільки спортсменів? '))
for i in range(n):
    name = input('Прізвище: ')
    # вага у спробах через пробіл, незарахована спроба = 0
    weights = list(map(float, input('Вага у спробах через пробіл: ').split()))
    athletes[name] = weights

total = {}
best = {}
for name in athletes:
    counted = []
    for w in athletes[name]:
        if w > 0:
            counted.append(w)
    total[name] = sum(counted)
    best[name] = max(counted, default=0)

print('Трійка за сумарною вагою:')
for name in sorted(total, key=total.get, reverse=True)[:3]:
    print(name, total[name])

print('Трійка за найкращою спробою:')
for name in sorted(best, key=best.get, reverse=True)[:3]:
    print(name, best[name])