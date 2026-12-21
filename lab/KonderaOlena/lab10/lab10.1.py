filename = "sales.txt"

while True:
    print("\n1 - Створити файл")
    print("2 - Додати запис")
    print("3 - Вивести таблицю")
    print("0 - Вихід")
    
    choice = input("Ваш вибір: ")

    if choice == "1":
        f = open(filename, "w", encoding="utf-8")
        f.close()
        print("Файл створено!")

    elif choice == "2":
        code = input("Код покупця: ")
        name = input("Назва товару: ")
        price = input("Ціна за одиницю: ")
        count = input("Продана кількість: ")

        f = open(filename, "a", encoding="utf-8")
        f.write(f"{code};{name};{price};{count}\n")
        f.close()
        print("Запис збережено!")

    elif choice == "3":
        f = open(filename, "r", encoding="utf-8")
        lines = f.readlines()
        f.close()

        print("\nКод покупця\t| Назва товару\t| Ціна\t| Кількість")
        print("-" * 50)
        
        for line in lines:
            code, name, price, count = line.strip().split(";")
            print(f"{code}\t\t| {name}\t| {price}\t| {count}")

    elif choice == "0":
        print("Вихід з програми.")
        break

    else:
        print("Невірна команда!")