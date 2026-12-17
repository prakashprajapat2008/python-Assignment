import csv
with open("dev.csv", "a", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    file.write("\n103, Amit")
file.close()

