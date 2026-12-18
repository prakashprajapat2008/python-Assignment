import json

with open('out.json', 'r', encoding='utf-8') as file:
    student = json.load(file)
print(f"Name: {student['name']}")
print(f"Age: {student['age']}")
print(f"Course: {student['course']}")


