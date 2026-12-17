import json
with open("out.json", "r", encoding="utf-8", newline="") as file:
    s = json.load(file)
    print("Name:", s["name"])
    print("Age:", s["age"])
    print("Course:", s["course"])
file.close()

