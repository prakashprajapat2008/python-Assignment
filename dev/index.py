import json

with open('out.json', 'r', encoding='utf-8') as file:
    students = json.load(file)

for student in students:
    for key, value in student.items():
        print(f"{key.title()}: {value}")
    print()

