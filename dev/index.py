with open("out.txt", "r", encoding="utf-8") as file:
    data = file.read()
numbers = data.strip("[]").split(",")
total = 0
for i in numbers:
    total += int(i)
print(total)
