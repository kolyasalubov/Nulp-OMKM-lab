import csv

DATABASE_FILENAME = 'session.csv'

def get_student_grades(student_row: dict[str, str]) -> list[int]:
    """Повертає список оцінок студента з 5 предметів."""
    grades = []
    for subject_index in range(1, 6):
        grade_value = int(student_row[f'grade{subject_index}'])
        grades.append(grade_value)
    return grades

def print_students_header() -> None:
    """Виводить заголовок повної таблиці студентів."""
    line = '-' * 125
    print(line)
    print(
        'Група'.ljust(10) + 'Прізвище'.ljust(15) +
        'Предмет 1'.ljust(14) + 'Оц.1'.ljust(6) +
        'Предмет 2'.ljust(14) + 'Оц.2'.ljust(6) +
        'Предмет 3'.ljust(14) + 'Оц.3'.ljust(6) +
        'Предмет 4'.ljust(14) + 'Оц.4'.ljust(6) +
        'Предмет 5'.ljust(14) + 'Оц.5'
    )
    print(line)

def print_student_row(student_row: dict[str, str]) -> None:
    """Виводить один рядок таблиці з даними студента та його оцінками."""
    group_str = student_row['group_code'].ljust(10)
    name_str = student_row['last_name'].ljust(15)
    row_text = group_str + name_str
    for subject_index in range(1, 6):
        subject_name = student_row[f'subject{subject_index}'].ljust(14)
        grade_text = student_row[f'grade{subject_index}'].ljust(6)
        row_text += subject_name + grade_text
    print(row_text)

def find_excellent_students(filename: str) -> None:
    """Знаходить і виводить студентів, які отримали '5' з усіх предметів."""
    is_found = False
    with open(filename, 'r', newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for student_row in reader:
            student_grades = get_student_grades(student_row)
            if all(grade == 5 for grade in student_grades):
                if not is_found:
                    print_students_header()
                    is_found = True
                print_student_row(student_row)
    if is_found:
        print('-' * 125)
    else:
        print('Студентів, які отримали "5" з усіх предметів, не знайдено.')

def show_students_rating(filename: str) -> None:
    """Формує та виводить рейтинг студентів за спаданням середнього балу."""
    students_rating_list = []
    with open(filename, 'r', newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for student_row in reader:
            student_grades = get_student_grades(student_row)
            average_grade = sum(student_grades) / len(student_grades)
            students_rating_list.append((average_grade, student_row))

    if not students_rating_list:
        print('Файл порожній, даних про студентів немає.')
        return

    students_rating_list.sort(key=lambda item: item[0], reverse=True)

    line = '-' * 45
    print(line)
    print('Місце'.ljust(8) + 'Група'.ljust(10) + 'Прізвище'.ljust(15) + 'Середній бал')
    print(line)

    position = 1
    for average_grade, student_row in students_rating_list:
        row_text = (
            str(position).ljust(8) +
            student_row['group_code'].ljust(10) +
            student_row['last_name'].ljust(15) +
            f'{average_grade:.2f}'
        )
        print(row_text)
        position += 1
        print(line)


choice_for_user = 4
while choice_for_user != 0:
    print('Оберіть потрібну дію:')
    print('1 - вивести список студентів, які отримали "5" з усіх предметів')
    print('2 - вивести рейтинг студентів (середня оцінка за спаданням)')
    print('0 - завершити роботу програми')
    choice_for_user = int(input('>>> '))
    if choice_for_user == 1:
        find_excellent_students(DATABASE_FILENAME)
    elif choice_for_user == 2:
        show_students_rating(DATABASE_FILENAME)