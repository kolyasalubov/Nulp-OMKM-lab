import csv

db_name = 'cars.csv'
columns = ['brand', 'model', 'body', 'volume', 'year', 'price']


def input_car():
    return {'brand': input('Марка: '), 'model': input('Модель: '),
            'body': input('Тип кузова: '),
            'volume': float(input("Об'єм двигуна: ").replace(',', '.')),
            'year': int(input('Рік випуску: ')),
            'price': float(input('Ціна: ').replace(',', '.'))}


def write_cars(mode):
    with open(db_name, mode, newline='', encoding='cp1251') as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        if mode == 'w':
            writer.writeheader()
        again = 1
        while again > 0:
            writer.writerow(input_car())
            again = int(input('Ще одне авто? 1 - так, 0 - ні: '))


def read_all():
    with open(db_name, 'r', newline='', encoding='cp1251') as f:
        print(f"{'Марка':<12}{'Модель':<14}{'Кузов':<12}{'Двигун':>8}{'Рік':>8}{'Ціна':>12}")
        print('-' * 66)
        for r in csv.DictReader(f):
            print(f"{r['brand']:<12}{r['model']:<14}{r['body']:<12}"
                  f"{r['volume']:>8}{r['year']:>8}{r['price']:>12}")


choice = 4
while choice != 0:
    print('1 - створити базу\n2 - додати авто\n3 - переглянути\n0 - вихід')
    choice = int(input('>>>'))
    if choice == 1:
        write_cars('w')
    elif choice == 2:
        write_cars('a')
    elif choice == 3:
        read_all()