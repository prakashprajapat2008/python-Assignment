import csv
import json

with open("dev.csv", "r") as f:
    data = list(csv.DictReader(f))
for row in data:
    row["marks"] = int(row["marks"])

with open("students.json", "w") as f:
    json.dump(data, f, indent=4)