import csv
with open("dev.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for i in reader:
        print(i["name"],":",i["marks"])
        print(f"{i['name']}: {i['marks']}")
file.close()