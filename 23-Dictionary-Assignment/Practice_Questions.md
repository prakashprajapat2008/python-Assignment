# Practice Questions

## Strings

### 1. Count letters

Read a line of text. Count only the letters. Ignore spaces, digits and punctuation.

**Input**

```text
Room 12-B!
```

**Output**

```text
Letters = 5
```

**Your output:**

```python 
text = input("Enter Your Letters :- ")
c = 0
for ch in text:
    if ch.isalpha():
        c = c + 1
print("Letters :- ", c)

=>

Enter Your Letters :- Room 12-B!
Letters :-  5

 ```

### 2. Count digits and spaces

Read a line of text. Count digits and spaces separately. Count each digit of a number.

**Input**

```text
Bus 24 at 9
```

**Output**

```text
Digits = 3
Spaces = 3
```

**Your output:**

```python 
text = input("Enter Your Text :- ")
d = 0
s = 0
for ch in text:
    if ch.isdigit():
        d += 1
    elif ch == " ":
        s += 1
print("Digits :- ", d)
print("Spaces :- ", s)

=>

Enter Your Text :- Bus 24 at 9
Digits :-  3
Spaces :-  3

 ```

### 3. Find a letter

Read a line of text and then a single letter. Count how many times the letter appears, ignoring case.

**Input**

```text
Banana Shake
A
```

**Output**

```text
Count = 4
```

**Your output:**

```python 
text = input("Enter Your Text :- ")
c = 0
for chr in text:
    if chr == "a":
        c = c + 1
print("Count a :- ", c)

=>

Enter Your Text :- Banana Shake
Count a :-  4

 ```

### 4. Count vowels

Read a line of text. Count all vowels, including repeated vowels. Ignore non-letter characters.

**Input**

```text
AUEIO 2.0!
```

**Output**

```text
Vowels = 5
```

**Your output:**

```python 
text = input("Enter Your Text :- ")
c = 0
for chr in text:
    if chr in "AUEIO":
        c = c + 1
print("Vowels :- ", c)

=>

Enter Your Text :- AUEIO 2.0!
Vowels :-  5

 ```

### 5. Count consonants

Read a line of text. Count only letters that are not vowels. Ignore digits, punctuation and spaces.

**Input**

```text
Fast Train 7!
```

**Output**

```text
Consonants = 6
```

**Your output:**

```python 
text = input("Enter Your Text :- ")
c = 0
for chr in text:
    if chr.isalpha():
        if chr not in "aeiou":
            c = c + 1
print("Vowels :- ", c)

=>

Enter Your Text :- Fast Train 7!
Vowels :-  6

 ```

### 6. Check the case of letters

Read a product code. Count uppercase and lowercase letters separately. Ignore all other characters.

**Input**

```text
AbC-12xYz
```

**Output**

```text
Uppercase = 3
Lowercase = 3
```

**Your output:**

```python 
text = input("Enter Your Text :- ")
u = 0
l = 0
for ch in text:
    if ch.isupper():
        u = u + 1
    elif ch.islower():
        l = l + 1
print("Uppercase :- ", u)
print("Lowercase :- ", l)

=>

Enter Your Text :- AbC-12xYz
Uppercase :-  3
Lowercase :-  3

 ```

### 7. Analyse a signboard

Read a signboard message. Count vowels and consonants separately. Treat uppercase and lowercase letters alike. Ignore spaces, digits and punctuation.

**Input**

```text
Gate 4: Open!
```

**Output**

```text
Vowels = 4
Consonants = 4
```

**Your output:**

```python 
text = input("Enter Your Text :- ")
v = 0
c = 0
for ch in text:
    if ch.lower() in "aeiou":
        v = v + 1
    elif ch.isalpha():
        c = c + 1
print("Vowels :- ", v)
print("Consonants :- ", c)

=>

Enter Your Text :- Gate 4: Open!
Vowels :-  4
Consonants :-  4

 ```

### 8. Inspect a username

Read a username. Count uppercase and lowercase letters separately. Ignore digits, underscores and other symbols.

**Input**

```text
Code_Lab42X
```

**Output**

```text
Uppercase = 3
Lowercase = 5
```

**Your output:**

```python 
text = input("Enter Your Text :- ")
u = 0
l = 0
for ch in text:
    if ch.isupper():
        u = u + 1
    elif ch.islower():
        l = l + 1
print("Uppercase :- ", u)
print("Lowercase :- ", l)

=>

Enter Your Text :- Code_Lab42X
Uppercase :-  3
Lowercase :-  5

 ```

## Lists

### 9. Add daily sales

Read a list of integer sales amounts. Print the total.

**Input**

```text
120 80 50 100
```

**Output**

```text
Total = 350
```

**Your output:**

```python 
t = 0
b = []
for i in range(1,5):
    s = int(input("Enter Your sales :- "))
    b.append(s)
print(b)
for i in b:
    t += i
print("Total = ", t)

=>

Enter Your sales :- 120
Enter Your sales :- 80
Enter Your sales :- 50
Enter Your sales :- 100
[120, 80, 50, 100]
Total =  350

 ```

### 10. Count even and odd numbers

Read a list of integers. Count even and odd values separately. Zero is even.

**Input**

```text
0 3 8 5 10 12
```

**Output**

```text
Even = 4
Odd = 2
```

**Your output:**

```python 
e = 0
o = 0
b = []
for i in range(1, 7):
    s = int(input("Enter Your sales: "))
    b.append(s)
print(b)
for i in b:
    if i % 2 == 0:
        e += 1
    else:
        o += 1
print("Even =", e)
print("Odd =", o)

=>

Enter Your sales: 0
Enter Your sales: 3
Enter Your sales: 8
Enter Your sales: 5
Enter Your sales: 10
Enter Your sales: 12
[0, 3, 8, 5, 10, 12]
Even = 4
Odd = 2

 ```

### 11. Count a chosen value

Read a list of integers. Read a target integer on the next line. Print how often it appears, or 0 if it is missing.

**Input**

```text
4 2 4 7 4 8
4
```

**Output**

```text
Count = 3
```

**Your output:**

```python 
t = 0
b = []
for i in range(1, 7):
    s = int(input("Enter Your sales: "))
    b.append(s)
print(b)
for i in b:
    if i == 4:
        t += 1
print("Count =", t)

=>

Enter Your sales: 4
Enter Your sales: 2
Enter Your sales: 4
Enter Your sales: 7
Enter Your sales: 4
Enter Your sales: 8
[4, 2, 4, 7, 4, 8]
Count = 3

 ```

### 12. Find the temperature range

Read a list of integer temperatures. Print the highest and lowest temperatures, then their difference.

**Input**

```text
-3 4 0 9 -1
```

**Output**

```text
Highest = 9
Lowest = -3
Difference = 12
```

**Your output:**

```python 
h = 0
l = 0
b = []
for i in range(1, 6):
    s = int(input("Enter Your sales: "))
    b.append(s)
print(b)
for i in b:
    if i > h:
        h = i
    if i < l:
        l = i
print("Highest =", h)
print("Lowest =", l)
print("Difference =", h - l)

AND-----------------------------------------------

h = 0
l = 0
b = []
for i in range(1, 6):
    s = int(input("Enter Your sales: "))
    b.append(s)
print(b)
h = max(b)
l = min(b)
print("Highest =", h)
print("Lowest =", l)
print("Difference =", h - l)

=>

Enter Your sales: -3
Enter Your sales: 4
Enter Your sales: 0
Enter Your sales: 9
Enter Your sales: -1
[-3, 4, 0, 9, -1]
Highest = 9
Lowest = -3
Difference = 12

 ```

### 13. Busiest day

Read the number of visitors for each day. Print the largest visitor count and the number of days that reached it.

**Input**

```text
18 24 21 24 19 24
```

**Output**

```text
Most visitors = 24
Days = 3
```

**Your output:**

```python 
m = 0
d = 0
b = []
for i in range(1, 7):
    s = int(input("Enter Your sales: "))
    b.append(s)
print(b)
for i in b:
    c = b.count(i)
    if c > d:
        d = c
        m = i
print("Most visitors =", m)
print("Days =", d)

=>

Enter Your sales: 18
Enter Your sales: 24
Enter Your sales: 21
Enter Your sales: 24
Enter Your sales: 19
Enter Your sales: 24
[18, 24, 1, 24, 1, 24]
Most visitors = 24
Days = 3

 ```

### 14. Cheapest ticket

Read a list of ticket prices in whole rupees. Print the lowest price and how many tickets have that price.

**Input**

```text
150 120 180 120 160
```

**Output**

```text
Lowest price = 120
Tickets = 2
```

**Your output:**

```python 
t = 0
b = []
for i in range(1, 6):
    s = int(input("Enter Your sales: "))
    b.append(s)
print(b)
for i in b:
    if i == 120:
        t += 1
print("Lowest price =",b[1])
print("Tickets =", t)

=>

Enter Your sales: 150
Enter Your sales: 120
Enter Your sales: 180
Enter Your sales: 120
Enter Your sales: 160
[150, 120, 180, 120, 160]
Lowest price = 120
Tickets = 2

 ```

### 15. Best jump

Read a list of jump distances in centimetres. Print the longest distance and how many jumps reached it.

**Input**

```text
145 160 155 160 148
```

**Output**

```text
Longest jump = 160
Count = 2
```

**Your output:**

```python 
t = 0
b = []
for i in range(1, 6):
    s = int(input("Enter Your sales: "))
    b.append(s)
print(b)
m = 0
for i in b:
    if i > m:
        m = i
        t += 1
print("Longest jump =", m)
print("Count =", t)

=>

Enter Your sales: 145
Enter Your sales: 160
Enter Your sales: 155
Enter Your sales: 160
Enter Your sales: 148
[145, 160, 155, 160, 148]
Longest jump = 160
Count = 2

 ```

### 16. Fastest lap

Read a list of lap times in seconds. Print the fastest time and how many laps took that time.

**Input**

```text
58 54 56 54 60 54
```

**Output**

```text
Fastest time = 54
Count = 3
```

**Your output:**

```python 
f = 0
d = 0
b = []
for i in range(1, 7):
    s = int(input("Enter Your sales: "))
    b.append(s)
print(b)
for i in b:
    c = b.count(i)
    if c > d:
        d = c
        f = i
print("Fastest time =", f)
print("Count  =", d)

=>

Enter Your sales: 58
Enter Your sales: 54
Enter Your sales: 56
Enter Your sales: 54
Enter Your sales: 60
Enter Your sales: 54
[58, 54, 56, 54, 60, 54]
Fastest time = 54
Count  = 3

 ```

## Sets

### 17. Remove repeated numbers

Read integers into a set. Print the distinct numbers in ascending order, separated by spaces.

**Input**

```text
9 3 9 1 3 5
```

**Output**

```text
1 3 5 9
```

**Your output:**

```python 
b = set()
for i in range(1, 7):
    s = int(input("Enter Your sales: "))
    b.add(s)
print(b)

=>

Enter Your sales: 1
Enter Your sales: 3
Enter Your sales: 5
Enter Your sales: 9
Enter Your sales: 3
Enter Your sales: 9
{1, 3, 5, 9}

 ```

### 18. Count different cities

Read a line of single-word city names. Use a set to count different cities. The same city always has the same spelling and case.

**Input**

```text
Pune Surat Pune Kalol Surat
```

**Output**

```text
Cities = 3
```

**Your output:**

```python 
c = 0
b = set()
for i in range(1, 6):
    s = str(input("Enter Your sales: "))
    b.add(s)
print(b)
for i in b:
        c += 1
print("cities =",c)

=>

Enter Your sales: Pune   
Enter Your sales: Surat
Enter Your sales: Pune
Enter Your sales: Kalol
Enter Your sales: Surat
{'Surat', 'Pune', 'Kalol'}
cities = 3

 ```

### 19. Check a seat number

Read booked seat numbers into a set. Read a seat number on the next line. Print Booked if it is present or Available otherwise.

**Input**

```text
5 9 12 15
9
```

**Output**

```text
Booked
```

**Your output:**

```python 
b = set()
for i in range(1, 5):
    s = int(input("Enter Your sales :- "))
    b.add(s)
print(b)
m = int(input("Enter Your Value :- "))
if m in b:
    print("Booked")

=>

Enter Your sales :- 5
Enter Your sales :- 9
Enter Your sales :- 12
Enter Your sales :- 15
{9, 12, 5, 15}
Enter Your Value :- 9
Booked

 ```

### 20. Count repeated scans

Read the barcode numbers scanned at a counter. Use a set to count scans after the first scan of each barcode. Three scans of one barcode count as two repeats.

**Input**

```text
10 20 10 10 30 20
```

**Output**

```text
Repeat scans = 3
```

**Your output:**

```python 
b = set()
c = 0
for i in range(1, 7):
    s = int(input("Enter Barcode :- "))
    if s in b:
        c += 1
    else:
        b.add(s)
print("Repeat scans =", c)

=>

Enter Barcode :- 10
Enter Barcode :- 20
Enter Barcode :- 10
Enter Barcode :- 10
Enter Barcode :- 30
Enter Barcode :- 20
Repeat scans = 3

 ```

### 21. Find common hobbies

Read two lines of lowercase, single-word hobbies, one line per person. Use sets to count how many different hobbies they share.

**Input**

```text
chess music cricket
music dance chess chess
```

**Output**

```text
Shared hobbies = 2
```

**Your output:**

```python 


=>



 ```

### 22. Combine two guest lists

Read two lines of guest IDs. Use sets to count how many different guests appear on either or both lists.

**Input**

```text
11 12 13 12
13 14 15
```

**Output**

```text
Guests = 5
```

**Your output:**

```python 


=>



 ```

### 23. Count library visitors

Read library card numbers recorded at the entrance. A reader may enter several times. Use a set to print how many different readers visited.

**Input**

```text
41 42 41 43 42 44 45
```

**Output**

```text
Readers = 5
```

**Your output:**

```python 
b = set()
c = 0
for i in range(1, 8):
    s = int(input("Enter Barcode :- "))
    b.add(s)
print(b)
for i in b:
    c += 1
print("Readers =", c)

=>

Enter Barcode :- 41
Enter Barcode :- 42
Enter Barcode :- 41
Enter Barcode :- 43
Enter Barcode :- 42
Enter Barcode :- 44
Enter Barcode :- 45
{41, 42, 43, 44, 45}
Readers = 5

 ```

### 24. Check a parcel

Read the parcel IDs ready for collection into a set. Read one parcel ID on the next line. Print Ready if it is present or Pending otherwise.

**Input**

```text
701 703 707 709
705
```

**Output**

```text
Pending
```

**Your output:**

```python 
b = set()
for i in range(1, 5):
    s = int(input("Enter Your set :- "))
    b.add(s)
print(b)
p = int(input("Enter Your Value :- "))
if p in b:
    print("Not Pending")
else:
    print("Pending")

=>

Enter Your set :- 701
Enter Your set :- 703
Enter Your set :- 707
Enter Your set :- 709
{709, 707, 701, 703}
Enter Your Value :- 705
Pending

 ```

## Dictionaries

### 25. Look up a mark

Read space-separated student names on the first line and their marks on the second. Store each name and its corresponding integer value in a dictionary. Read a name on the third line. Print the mark for that name or Not found if the name is missing.

**Input**

```text
Riya Aman Neha
78 91 84
Neha
```

**Output**

```text
84
```

**Your output:**

```python 
b = {}
for i in range(1,4):
    k = str(input("Enter You Key :- "))
    v = int(input("Enter Your Value :- "))
    b[k] = v
print(b)
n = input("Enter Your Name :- ")
if n in b:
    print(b[n])

=>

Enter You Key :- Riya
Enter Your Value :- 78
Enter You Key :- Aman
Enter Your Value :- 91
Enter You Key :- Neha
Enter Your Value :- 84
{'Riya': 78, 'Aman': 91, 'Neha': 84}
Enter Your Name :- Neha
84

 ```

### 26. Check a product

Read space-separated product names on the first line and their prices on the second. Store each name and its corresponding integer value in a dictionary. Read a product name on the third line. Print its price or Not found if it is missing.

**Input**

```text
pen file bag
10 25 400
book
```

**Output**

```text
Not found
```

**Your output:**

```python 
b = {}
for i in range(1,4):
    k = str(input("Enter You Key :- "))
    v = int(input("Enter Your Value :- "))
    b[k] = v
print(b)
n = input("Enter Your Name :- ")
if n in b:
    print(b[n])
else:
    print("Not Found")

=>

Enter You Key :- pen
Enter Your Value :- 10
Enter You Key :- file
Enter Your Value :- 25
Enter You Key :- bag
Enter Your Value :- 400
{'pen': 10, 'file': 25, 'bag': 400}
Enter Your Name :- book
Not Found

 ```

### 27. Update stock

Read space-separated product names on the first line and their stock quantities on the second. Store each name and its corresponding integer value in a dictionary. The third line contains an existing product name and the quantity received. Add it to the current stock and print the updated quantity for that product.

**Input**

```text
pen pencil eraser
8 12 5
pencil 6
```

**Output**

```text
pencil = 18
```

**Your output:**

```python 
b = {}
for i in range(1,4):
    k = str(input("Enter You Key :- "))
    v = int(input("Enter Your Value :- "))
    b[k] = v
print(b)
n = input("Enter Your Name :- ")
v = int(input("Enter Your Number :- "))
if n in b:
    s = (b[n])
    print("pencil =",s+v)

=>

Enter You Key :- pen
Enter Your Value :- 8
Enter You Key :- pencil
Enter Your Value :- 12
Enter You Key :- eraser
Enter Your Value :- 5
{'pen': 8, 'pencil': 12, 'eraser': 5}
Enter Your Name :- pencil
Enter Your Number :- 6
pencil = 18

 ```

### 28. Find the top scorer

Read space-separated student names on the first line and their scores on the second. Store each name and its corresponding integer value in a dictionary. Print the name and score of the student with the highest score. Assume only one student has the highest score.

**Input**

```text
Ira Dev Noor
75 88 93
```

**Output**

```text
Name = Noor
Score = 93
```

**Your output:**

```python 


=>



 ```

### 29. Count word frequencies

Read lowercase words. Use a dictionary to count each word. Print each word and its count on a separate line in the order the words first appeared.

**Input**

```text
red blue red green blue red
```

**Output**

```text
red = 3
blue = 2
green = 1
```

**Your output:**

```python 
b = {}
for i in range(1, 7):
    v = input("Enter Your Name :- ")
    if v in b:
        b[v] += 1
    else:
        b[v] = 1
print(b)
for i in b:
    print(i, "=", b[i])

=>

Enter Your Name :- red
Enter Your Name :- blue
Enter Your Name :- red
Enter Your Name :- green
Enter Your Name :- blue
Enter Your Name :- red
{'red': 3, 'blue': 2, 'green': 1}
red = 3
blue = 2
green = 1

 ```

### 30. Count votes

Read candidate names, one per vote, on the first line. Build a dictionary of vote counts. Read a candidate name on the next line. Print their vote count, including 0 if absent.

**Input**

```text
Asha Ravi Asha Mira Ravi Asha
Ravi
```

**Output**

```text
Votes = 2
```

**Your output:**

```python 
b = {}
for i in range(1, 7):
    v = input("Enter Name :- ")
    if v in b:
        b[v] += 1
    else:
        b[v] = 1
n = input("Enter Your Name :- ")
if n in b:
    print("Votes =", b[n])

=>

Enter Name :- Asha
Enter Name :- Ravi
Enter Name :- Asha
Enter Name :- Mira
Enter Name :- Ravi
Enter Name :- Asha
Enter Your Name :- Ravi
Votes = 2

 ```

## Tuples

### 31. Read the ends

Store a line of integers in a tuple. Print the first and last elements.

**Input**

```text
14 8 20 9
```

**Output**

```text
First = 14
Last = 9
```

**Your output:**

```python 
b = ()
for i in range(1, 5):
    v = input("Enter Your Number :- ")
    b = b + (v,)
print(b)
print("First =", b[0])
print("Last =", b[-1])

=>

Enter Your Number :- 14
Enter Your Number :- 8
Enter Your Number :- 20
Enter Your Number :- 9
('14', '8', '20', '9')
First = 14
Last = 9

 ```

### 32. Unpack a date

Read three integers representing day, month and year. Store them in a tuple, unpack it into three variables and print each value.

**Input**

```text
15 8 2026
```

**Output**

```text
Day = 15
Month = 8
Year = 2026
```

**Your output:**

```python 
b = ()
for i in range(1, 4):
    v = input("Enter Your Number :- ")
    b = b + (v,)
print(b)
print("Day =", b[0])
print("Month =", b[1])
print("Year =", b[-1])

AND

b = ()
for i in range(1, 2):
    d = input("Enter Your Day :- ")
    m = input("Enter Your Month :- ")
    y = input("Enter Your Year :- ")
    b = b + (d,) + (m,) + (y,)
print(b)
print("Day =", b[0])
print("Month =", b[1])
print("Year =", b[-1])

=>

Enter Your Number :- 15
Enter Your Number :- 8
Enter Your Number :- 2026
('15', '8', '2026')
Day = 15
Month = 8
Year = 2026

 ```

### 33. Slice a tuple

Read at least three integers into a tuple. Use slicing to print a tuple containing the first three values.

**Input**

```text
4 7 2 8 9
```

**Output**

```text
(4, 7, 2)
```

**Your output:**

```python 
b = ()
for i in range(1, 6):
    v = input("Enter Your Number :- ")
    b = b + (v,)
print(b)
print(b[0:3])

=>

Enter Your Number :- 4
Enter Your Number :- 7
Enter Your Number :- 2
Enter Your Number :- 8
Enter Your Number :- 9
('4', '7', '2', '8', '9')
('4', '7', '2')

 ```

### 34. Count a size

Store shoe sizes in a tuple. Read a requested size on the next line and print how many pairs match it.

**Input**

```text
7 8 9 8 6 8
8
```

**Output**

```text
Pairs = 3
```

**Your output:**

```python 
b = ()
for i in range(1, 7):
    v = input("Enter Your Number :- ")
    b = b + (v,)
print(b)
print("Pairs =", b.count("8"))

=>

Enter Your Number :- 7
Enter Your Number :- 8
Enter Your Number :- 9
Enter Your Number :- 8
Enter Your Number :- 6
Enter Your Number :- 8
('7', '8', '9', '8', '6', '8')
Pairs = 3

 ```

### 35. Find the first position

Store a line of integers in a tuple. Read a target on the next line. Print the first index of the target, starting from 0. Print -1 if it is missing.

**Input**

```text
20 40 60 40
40
```

**Output**

```text
Index = 1
```

**Your output:**

```python 
b = ()
for i in range(1, 5):
    v = input("Enter Your Number :- ")
    b = b + (v,)
print(b)
print("Index =", b.index("40"))

=>

Enter Your Number :- 20
Enter Your Number :- 40
Enter Your Number :- 60
Enter Your Number :- 40
('20', '40', '60', '40')
Index = 1

 ```

### 36. Check delivery times

Store delivery times in minutes in a tuple. Print the shortest time and the number of deliveries that took that long.

**Input**

```text
32 25 29 25 31
```

**Output**

```text
Shortest time = 25
Deliveries = 2
```

**Your output:**

```python 
b = ()
for i in range(1, 6):
    v = int(input("Enter Your Number: "))
    b = b + (v,)
print(b)
s = b[0]
for i in b:
    if i < s:
        s = i
print("Shortest time =", s)
print("Deliveries =", b.count(s))

=>

Enter Your Number: 32
Enter Your Number: 25
Enter Your Number: 29
Enter Your Number: 25
Enter Your Number: 31
(32, 25, 29, 25, 31)
Shortest time = 25
Deliveries = 2

 ```
