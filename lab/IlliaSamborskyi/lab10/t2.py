import csv

db_name = 'vacancies.csv'
table_format = '%-12s %-20s %-11s %-24s %8s'


def read_vacancies(filename):
    with open(filename, 'r', newline='', encoding='cp1251') as file:
        return list(csv.DictReader(file))


def print_table(vacancies):
    print(table_format % ('Компанія', 'Позиція', 'Мова', 'Вимоги', 'Зарплата'))
    for row in vacancies:
        print(table_format % (row['company'], row['position'], row['language'],
                              row['requirements'], row['salary']))


def find_by_language_and_salary(filename):
    language = input('Введіть мову програмування\n>> ')
    salary_from = int(input('Зарплата від ($)\n>> '))
    salary_to = int(input('Зарплата до ($)\n>> '))
    found = []
    for row in read_vacancies(filename):
        if row['language'].lower() == language.lower():
            if salary_from <= int(row['salary']) <= salary_to:
                found.append(row)
    if found:
        print_table(found)
    else:
        print('Вакансій за вказаними умовами не знайдено')


def find_by_company(filename):
    company = input('Введіть назву компанії\n>> ')
    found = []
    for row in read_vacancies(filename):
        if row['company'].lower() == company.lower():
            found.append(row)
    if found:
        print_table(found)
    else:
        print('Вакансій цієї компанії не знайдено')


print_table(read_vacancies(db_name))
choise = 4
while choise != 0:
    print('Оберіть потрібну дію:')
    print('1 - пошук за мовою програмування та діапазоном зарплати')
    print('2 - усі вакансії вказаної компанії')
    print('0 - завершити роботу програми')
    choise = int(input('>>> '))
    if choise == 1:
        find_by_language_and_salary(db_name)
    elif choise == 2:
        find_by_company(db_name)
