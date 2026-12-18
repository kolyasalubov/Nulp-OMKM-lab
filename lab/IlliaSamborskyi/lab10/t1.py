import csv

db_name = 'vacancies.csv'
table_format = '%-12s %-20s %-11s %-24s %8s'
columns = ['company', 'position', 'language', 'requirements', 'salary']


def input_vacancy():
    company = input('Назва компанії: ')
    position = input('Назва позиції: ')
    language = input('Мова програмування: ')
    requirements = input('Вимоги до претендента: ')
    salary = int(input('Орієнтовна зарплата ($): '))
    return {'company': company, 'position': position, 'language': language,
            'requirements': requirements, 'salary': salary}


def print_table(vacancies):
    print(table_format % ('Компанія', 'Позиція', 'Мова', 'Вимоги', 'Зарплата'))
    for row in vacancies:
        print(table_format % (row['company'], row['position'], row['language'],
                              row['requirements'], row['salary']))


def write_new_file(filename):
    vacancies = []
    again = 1
    while again > 0:
        vacancies.append(input_vacancy())
        print('1 - додати ще одну вакансію')
        print('0 - зберегти дані і вийти')
        again = int(input('>>> '))
    with open(filename, 'w', newline='', encoding='cp1251') as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(vacancies)
    print('Нову базу вакансій створено')


def write_vacancy(filename, data):
    with open(filename, 'a', newline='', encoding='cp1251') as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writerow(data)


def read_all(filename):
    with open(filename, 'r', newline='', encoding='cp1251') as file:
        print_table(list(csv.DictReader(file)))


choise = 4
while choise != 0:
    print('Оберіть потрібну дію:')
    print('1 - створити/перестворити базу вакансій')
    print('2 - дописати нову вакансію в базу')
    print('3 - переглянути всі вакансії')
    print('0 - завершити роботу програми')
    choise = int(input('>>> '))
    if choise == 1:
        write_new_file(db_name)
    elif choise == 2:
        write_vacancy(db_name, input_vacancy())
    elif choise == 3:
        read_all(db_name)
