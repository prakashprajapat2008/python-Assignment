import json

with open("out.json", "w", encoding="utf-8") as file:
    profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
    json.dump(profile, file, indent=4)
file.close()



