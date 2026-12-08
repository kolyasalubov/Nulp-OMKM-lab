orders = {}

n = int(input('Введіть кількість замовлень: '))

for i in range(n):
    order_num = input(f'\nВведіть номер замовлення №{i + 1}: ')
    items = {}
    m = int(input(f'Скільки різних товарів у замовленні {order_num}? '))
    
    for j in range(m):
        product_name = input(f'  Назва товару {j + 1}: ')
        quantity = int(input(f'  Кількість одиниць товару "{product_name}": '))
        items[product_name] = items.get(product_name, 0) + quantity
        
    orders[order_num] = items

print('\nСформований словник замовлень:')
print(orders)

total_units = {}
product_frequency = {}

for order_num, items in orders.items():
    for product, qty in items.items():
        total_units[product] = total_units.get(product, 0) + qty
        product_frequency[product] = product_frequency.get(product, 0) + 1

print('\nСумарна кількість замовлених одиниць кожного товару:')
for product, total in total_units.items():
    print(f'- {product}: {total} шт.')

most_frequent_product = ''
max_orders_count = 0

for product, count in product_frequency.items():
    if count > max_orders_count:
        max_orders_count = count
        most_frequent_product = product

print(f'\nТовар, що найчастіше зустрічається в замовленнях: "{most_frequent_product}" (у {max_orders_count} замовленнях).')
