import random
import string

students_name = ['Богдан','Богдана','Андрій','Вікторія',
                  'Захар', 'Анастасія']
students_surname = ['Бех', 'Кривошликова', 'Орлюк', 'Бонадрчук',
                    'Христюк', 'Орлюк']

def generate_ticket_codes(count):
    ticket_codes = set() #set - не впускає дублікати
    while len(ticket_codes) < count:
        letter = random.choice(string.ascii_uppercase)
        number = (f"{random.randint(1000,9999)}")
        ticket_codes.add(f"{letter}{number}")
    return list(ticket_codes)

def student_course(count):
    students_course = list()
    while len(students_course) < count:
        number = random.randint(1,4)
        students_course.append(int(number))
    return list(students_course)

def medium_rating(count):
    student_rating = list()
    while len(student_rating) < count:
        number = random.randint(49,100)
        student_rating.append(int(number))
    return list(student_rating)

st_codes = generate_ticket_codes(6)
st_course = student_course(6)
st_rating = medium_rating(6)

students_data = {}

for code, name, surname,course,rating in zip(st_codes, students_name, 
                                             students_surname, st_course, 
                                             st_rating):
    students_data[code] = {
        "name": name,
        "surname": surname,
        "course": course ,
        "rating": rating,
    } 

#ДЛЯ ПРІЗВИЩ
surnames = []

for into in students_data.values():
    surnames.append(into["surname"])
if len(surnames)>len(set(surnames)):
    print("Є студент з таким прізвищем")
else:
    print("Всі прізвища різні")

#ДЛЯ СЕРЕДНЬОГО БАЛУ ПО КОЖНОМУ КУРСУ
course_ratings = {1: [], 2: [], 3: [], 4: []}

for into in students_data.values():
    course_ratings[into["course"]].append(into["rating"])

for course_num, ratings in course_ratings.items():
    if len(ratings) > 0:
        medium_rating = sum(ratings) / len(ratings)
        print(f"Курс {course_num}: {medium_rating:.2f}")
    else:
        print(f"На {course_num} курсі нема студентів")