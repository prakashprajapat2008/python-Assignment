import json
m = 0
with open("out.json","r",encoding="utf-8",newline="") as file:
    a=json.load(file)
    m = a[0]["marks"]
    for i in a:  
        if int(i['marks'])>m:
                print(f"{i['name']}: {i['marks']}")