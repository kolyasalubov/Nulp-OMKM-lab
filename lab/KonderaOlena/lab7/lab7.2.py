vacancies = {
    "SoftServe - Python Developer": ["Python", "Django", "SQL", "Git"],
    "EPAM - Frontend Developer": ["JavaScript", "React", "HTML", "CSS", "Git"],
    "GlobalLogic - Data Analyst": ["Python", "SQL", "Pandas"],
    "N-iX - Java Developer": ["Java", "Spring", "SQL", "Docker"]
}

#  Пошук вакансій за обраною технологією
tech = input("Введіть технологію для пошуку (наприклад, Python): ")
found = []

for job in vacancies:
    if tech in vacancies[job]:
        found.append(job)

print("Знайдені вакансії:", found)

# Підрахунок кількості вакансій для кожної технології
counts = {}

for job in vacancies:
    for item in vacancies[job]:
        if item in counts:
            counts[item] = counts[item] + 1
        else:
            counts[item] = 1

print("\nКількість вакансій по технологіях:")
for item in counts:
    print(item, "-", counts[item])