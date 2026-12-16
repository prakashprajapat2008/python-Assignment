import json

with open('out.json', 'r', encoding='utf-8') as file:
    student = json.load(file)

print(student['name'][0])
print(student['marks'][1])