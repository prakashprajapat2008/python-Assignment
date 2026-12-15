import csv
with open('dev.csv', 'r', encoding='utf-8', newline='') as file:
    t = 0
    c = 0
    reader = csv.DictReader(file)
    for i in reader:
        marks = int(i["marks"])
        t += marks
        c += 1
        if marks >= 80:
            print(i["name"])
print("Total => ", t)
if c > 0:
    print("Av => ", t/c)
else:
    print("no")
