filename = "sales.txt"

while True:
    print("\n1 - Пошук за кодом покупця")
    print("2 - Пошук за назвою товару")
    print("0 - Вихід")
    
    choice = input("Ваш вибір: ")

    if choice == "1":
        search_code = input("Введіть код покупця: ")
        total_sum = 0

        f = open(filename, "r", encoding="utf-8")
        for line in f:
            code, name, price, count = line.strip().split(";")
            if code == search_code:
                print(name, "-", price, "грн,", count, "шт.")
                total_sum = total_sum + float(price) * int(count)
        f.close()

        print("Загальна вартість покупок:", total_sum, "грн")

    elif choice == "2":
        search_name = input("Введіть назву товару: ")
        total_count = 0

        f = open(filename, "r", encoding="utf-8")
        print("Коди покупців:")
        for line in f:
            code, name, price, count = line.strip().split(";")
            if name == search_name:
                print("-", code)
                total_count = total_count + int(count)
        f.close()

        print("Всього продано одиниць:", total_count)

    elif choice == "0":
        break