import json
import csv

with open("out.json", "r") as f:
    data = json.load(f)

with open("employees.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "department"])

    writer.writeheader()
    writer.writerows(data)