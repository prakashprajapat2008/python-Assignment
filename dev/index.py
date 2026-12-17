import csv

total = 0
count = 0
with open('dev.csv', 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        marks = int(row['marks'])
        total += marks
        count += 1
print('Total:', total)
if count > 0:
    print('Average:{:.2f}'.format(total / count))
else:
    print('No student records')


