product_prices = {
    "apple": 10,
    "bread": 39,
    "milk": 56,
    "cheese": 120,
    "eggs": 98,
}

orders_by_address = {
    "Stryiska 35": {"apple": 5, "bread": 2, "milk": 3},
    "Demnianska 26": {"cheese": 2, "eggs": 1, "milk": 1},
    "Lazarenka 41": {"apple": 10, "cheese": 1},
    "Virmenska 99": {"bread": 4, "eggs": 3, "cheese": 1},
}

total_cost_by_address = {}

for address, ordered_products in orders_by_address.items():
    order_total = 0
    for product_name, quantity in ordered_products.items():
        order_total += quantity * product_prices[product_name]
    total_cost_by_address[address] = order_total

print("Total order cost for each address:")
for address, order_total in total_cost_by_address.items():
    print(f"  {address}: {order_total}")

total_cost_by_product = {}

for ordered_products in orders_by_address.values():
    for product_name, quantity in ordered_products.items():
        if product_name not in total_cost_by_product:
            total_cost_by_product[product_name] = 0
        total_cost_by_product[product_name] += quantity * product_prices[product_name]

top_product_name = None
top_product_cost = -1

for product_name, product_total in total_cost_by_product.items():
    if product_total > top_product_cost:
        top_product_cost = product_total
        top_product_name = product_name

print(f"\nProduct with the highest total cost: {top_product_name} ({top_product_cost})")