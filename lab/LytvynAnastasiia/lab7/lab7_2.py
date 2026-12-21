import random
products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones', 'Webcam']

orders = {}
num_orders = 6
for number in range(1, 1 + num_orders):
    items = {}
    for name in random.sample(products, random.randint(1, 4)):
        items[name] = random.randint(1, 5)
    orders[number] = items

print('Orders:')
for number in orders.keys():
    print(number, ':', end=' ')
    for name in orders[number].keys():
        print(name, '-', orders[number][name], ';', end=' ')
    print()

total = {}
for number in orders.keys():
    for name in orders[number].keys():
        if name in total:
            total[name] += orders[number][name]
        else:
            total[name] = orders[number][name]

print('\nTotal quantity of each product ordered:')
for name in total.keys():
    print(name, ':', total[name])

count = {}
for number in orders.keys():
    for name in orders[number].keys():
        if name in count:
            count[name] += 1
        else:
            count[name] = 1

max_count = max(count.values())
print('\nProduct that appears most frequently in orders (in %d orders):' % max_count)
for name in count.keys():
    if count[name] == max_count:
        print(name)