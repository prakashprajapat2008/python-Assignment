import csv
with open("dev.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(['name', 'marks'])
    writer.writerows([["Pen", 10], ["Notebook", 50], ["Pencil", 5]])
file.close()