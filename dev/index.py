import csv

with open("dev.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    with open("passed.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "marks"])

        writer.writeheader()

        for row in reader:
            if int(row["marks"]) >= 40:
                writer.writerow(row)
