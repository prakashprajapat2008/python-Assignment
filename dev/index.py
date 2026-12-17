with open("marks.txt", "r") as file:
        data = file.read()
        with open("marks.txt", "a") as file:
                    if data != "" and not data.endswith("\n"):
                            file.write("\n")
                            file.write("Day 2: Learned file handling" + "\n")