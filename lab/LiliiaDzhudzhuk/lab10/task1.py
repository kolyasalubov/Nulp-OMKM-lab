import csv
import os

DATABASE_FILENAME = 'session.csv'
MIN_RECORDS = 5
MAX_RECORDS = 15

COLUMNS = [
    'group_code', 'last_name',
    'subject1', 'grade1',
    'subject2', 'grade2',
    'subject3', 'grade3',
    'subject4', 'grade4',
    'subject5', 'grade5'
]

def input_student() -> dict[str, str | int]:
    """Запитує дані про одного студента та його оцінки з 5 предметів."""
    group_code = input('Шифр групи: ')
    last_name = input('Прізвище студента: ')
    student_record = {
        'group_code': group_code,
        'last_name': last_name
    }
    for subject_index in range(1, 6):
        subject_name = input(f'Назва предмета {subject_index}: ')
        grade_value = int(input(f'Оцінка за предмет {subject_index}: '))
        student_record[f'subject{subject_index}'] = subject_name
        student_record[f'grade{subject_index}'] = grade_value
    return student_record

def count_records(filename: str) -> int:
    """Підраховує кількість записів (студентів) у CSV-файлі."""
    if not os.path.exists(filename):
        return 0
    count = 0
    with open(filename, 'r', newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for _ in reader:
            count += 1
    return count

def print_table(filename: str) -> None:
    """Виводить вміст CSV-файлу у вигляді відформатованої таблиці."""
    headers = [
        'Група', 'Прізвище',
        'Предмет 1', 'Оц.1',
        'Предмет 2', 'Оц.2',
        'Предмет 3', 'Оц.3',
        'Предмет 4', 'Оц.4',
        'Предмет 5', 'Оц.5'
    ]
    widths = [10, 15, 14, 6, 14, 6, 14, 6, 14, 6, 14, 6]
    line = '-' * sum(widths)
    print(line)
    header_row = ''
    for header, width in zip(headers, widths):
        header_row += header.ljust(width)
    print(header_row)
    print(line)
    with open(filename, 'r', newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for student_row in reader:
            row_str = ''
            for col_name, width in zip(COLUMNS, widths):
                cell_value = str(student_row[col_name])
                row_str += cell_value.ljust(width)
            print(row_str)
    print(line)

def write_new_file(filename: str) -> None:
    """Створює новий файл бази даних та заповнює його даними студентів."""
    students_list = []
    while True:
        students_list.append(input_student())
        if len(students_list) >= MAX_RECORDS:
            print(f'Досягнуто максимум — {MAX_RECORDS} записів.')
            break
        if len(students_list) >= MIN_RECORDS:
            print('Додати ще одного студента?')
            print('1 - так, додати ще;')
            print('0 - зберегти дані і вийти')
            if int(input('>>> ')) == 0:
                break
        else:
            print(f'Введено {len(students_list)} з мінімум {MIN_RECORDS}.')

    with open(filename, 'w', newline='', encoding='utf-8-sig') as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(students_list)
    print('Нову базу даних сесії створено')
    print_table(filename)

def append_student(filename: str) -> None:
    """Додає запис про одного нового студента в існуючий файл."""
    if not os.path.exists(filename):
        print('Файлу ще немає, спершу виконайте пункт 1.')
        return
    if count_records(filename) >= MAX_RECORDS:
        print(f'У файлі вже {MAX_RECORDS} записів, дописати не можна.')
        return
    with open(filename, 'a', newline='', encoding='utf-8-sig') as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)
        writer.writerow(input_student())
    print_table(filename)

choice_for_user = 4
while choice_for_user != 0:
    print('\nОберіть потрібну дію:')
    print('1 - створити/перестворити базу даних сесії')
    print('2 - дописати нового студента в базу')
    print('3 - переглянути всі записи в базі')
    print('0 - завершити роботу програми')
    choice_for_user = int(input('>>> '))
    if choice_for_user == 1:
        write_new_file(DATABASE_FILENAME)
    elif choice_for_user == 2:
        append_student(DATABASE_FILENAME)
    elif choice_for_user == 3:
        if os.path.exists(DATABASE_FILENAME):
            print_table(DATABASE_FILENAME)
        else:
            print('Файлу ще немає, спершу виконайте пункт 1.')