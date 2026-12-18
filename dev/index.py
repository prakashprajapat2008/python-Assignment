import json
import csv

with open("out.json", "r") as f:
    data = json.load(f)

with open("report.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "total", "average", "result"])

    for student in data:
        marks = list(student["marks"].values())
        total = sum(marks)
        avg = total / len(marks)

        if all(m >= 40 for m in marks):
            result = "Pass"
        else:
            result = "Fail"

        writer.writerow([student["name"], total, f"{avg:.2f}", result])