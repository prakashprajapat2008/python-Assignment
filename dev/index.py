import csv
with open("marks.txt","r",encoding="utf-8",newline="") as file:
    reader = csv.reader(file)
    for i in reader:
            print(i)
