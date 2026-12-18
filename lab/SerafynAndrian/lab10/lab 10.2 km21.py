import csv

db_name = 'cars.csv'


def show(r):
    print(f"{r['brand']:<12}{r['model']:<14}{r['body']:<12}"
          f"{r['volume']:>8}{r['year']:>8}{r['price']:>12}")


def search(brand, model, field, low, high):
    with open(db_name, 'r', newline='', encoding='cp1251') as f:
        print(f"{'Марка':<12}{'Модель':<14}{'Кузов':<12}{'Двигун':>8}{'Рік':>8}{'Ціна':>12}")
        print('-' * 66)
        for r in csv.DictReader(f):
            if (r['brand'] == brand and r['model'] == model
                    and low <= float(r[field]) <= high):
                show(r)


brand = input('Марка: ')
model = input('Модель: ')
print('1 - за діапазоном цін\n2 - за періодом випуску')
choice = int(input('>>>'))
if choice == 1:
    search(brand, model, 'price', float(input('Ціна від: ').replace(',', '.')),
          float(input('Ціна до: ').replace(',', '.')))
elif choice == 2:
    search(brand, model, 'year', int(input('Рік від: ')), int(input('Рік до: ')))