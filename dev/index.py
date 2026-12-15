with open("marks.txt", "r") as file:
    data = file.readlines()
    
with open("result.txt", "w") as file:
    for line in data:
        if line.strip():
            name, marks = line.split()

            if int(marks) >= 40:
                file.write(name + " Pass\n")
            else:
                file.write(name + " Fail\n")