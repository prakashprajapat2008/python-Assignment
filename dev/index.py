import json

with open('out.json', 'r', encoding='utf-8') as file:
    student = json.load(file)
    for key, value in student.items():
        print(f"{key.title()}: {value}")
file.close()

