freelancers_database = {
    "yuliana.dev@gmail.com": ["Python", "Django", "PostgreSQL", "Docker"],
    "olena.frontend@ukr.net": ["JavaScript", "React", "TypeScript", "HTML/CSS"],
    "maksym.backend@gmail.com": ["Python", "C++", "Docker", "PostgreSQL"],
    "taras.mobile@yahoo.com": ["Kotlin", "Java", "Android"],
    "katya.fullstack@gmail.com": ["Python", "React", "JavaScript", "Docker"]
}


print("Would you like to add a new freelancer to the base? (yes/no): ")
user_response = input().strip().lower()

while user_response == "yes":
    freelancer_email = input("Enter the freelancer's email address: ").strip()
    skills_input = input("Enter the skills separated by commas (for example: Python, Docker): ")
    skills_list = [tech.strip() for tech in skills_input.split(",") if tech.strip()]
    freelancers_database[freelancer_email] = skills_list

    print("Would you like to add another freelancer to the base? (yes/no): ")
    user_response = input().strip().lower()

print("Freelancers:")
for email, tech_stack in freelancers_database.items():
    print(f"• {email}:  {', '.join(tech_stack)}")


search_skill = input("\nEnter the skills to look for candidates: ").strip()

search_skills = [skill.strip().lower() for skill in search_skill.split(",") if skill.strip()]

matching_developers = []

for email, tech_stack in freelancers_database.items():
    tech_stack_lowercase = [tech.lower() for tech in tech_stack]

    if all(skill in tech_stack_lowercase for skill in search_skills):
        matching_developers.append(email)

print(f"\nDevelopers that possess the skills '{search_skill}':")

if matching_developers:
    for developer_email in matching_developers:
        print(f"  - {developer_email}")
else:
    print("No developers with such skills found")


skill_developer_count = {}

for email, tech_stack in freelancers_database.items():
    for skill in tech_stack:
        if skill in skill_developer_count:
            skill_developer_count[skill] += 1
        else:
            skill_developer_count[skill] = 1

print("Statistics:")
for skill_name, count_freelancers in sorted(skill_developer_count.items()):
    if count_freelancers <=1:
        print(f"{skill_name}: {count_freelancers} freelancer")
    else:
        print(f"{skill_name}: {count_freelancers} freelancers")