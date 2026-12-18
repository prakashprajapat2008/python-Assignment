import csv

p = input("Enter product name => ")
f = False
with open("dev.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for i in reader:
        if i["name"].lower() == p.lower():
            print(i["name"] + ": " + i["price"])
            f = True
            break
if not f:
    print("Product not found")