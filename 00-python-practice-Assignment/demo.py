# if 18 <= age <= 60:


# print("Hello, python!!")
# name="prakash"
# age=18
# Age="18"
# height = 5.8
# print(age,Age,height)
# print(type(age))
# print(type(height))
# print(type(name))
# print(type(name))
# age = 10
# height = 10.5
# Age = "10"
# d = True
# e = None
# print(type(age))
# print(type(height))
# print(type(Age))
# print(type(d))
# print(type(e))


# print(2**4//2*3)
# print(4//2*3)


# a = 10
# b = 5
# print(a + b)
# print(10 + 5.5)
# print(2.5 + 3.5)


# first_name = "John"
# last_name = "Smith"
# print(first_name + " " + last_name)

# print("Age: " + str(18))


# print(10.5 - 2.5)
# print(16//3)
# print(-10//3)
# print(-10%3)


# a="prakash"
# b="prajapat"
# print(b[7])
# print(b[-5])


# a="prakash"
# print(a[:4])
# print(a[:8])
# print(a[-5:7])
# print(a[-7:7])
# print(a[-2:-5])
# print(a[::-1])
# print(a[-5:-2])


# First_Name = "prakash"
# Last_Name = "kailash"
# full_name = First_Name + " " + Last_Name
# print(full_name)


# word = "Python"
# word = "J" + word[1:]
# print(word)
# word = "J" + word[4:1]
# print(word)


# name = "python"
# print(name.upper())

# name = "PYTHON"
# print(name.lower())

# text = "pYTHON PROGRAMMING"
# print(text.capitalize())

# text = "python programming language"
# print(text.title())

# text = "Python"
# print(text.swapcase())

# text = "HELLO"
# print(text.casefold())

# message = "Hello Python"
# print("Python" in message)
# print("Java" in message)

# message = "Hello Python"
# print("Java" not in message)

# text = "Hello Python"
# print(text.find("Python"))
# print(text.find("Java"))

# text = "Hello Python"
# print(text.index("Python"))

# text = "hello hello"
# print(text.count("hello"))

# word = "Programming"
# print(word[1:8:2])


# text = "Python"
# print(text[::2])
# print(text[1::2])
# print(text[::-1])
# print(text[3:6])
# print(text[5:])

# a = "prakash"
# print(a.startswith("pr"))
# print(a.endswith("sh"))


# a = "i like dev"
# new_a = a.replace("dev", "prakash")
# print(new_a)

# a = "papaya papaya papaya"
# print(a.replace("papaya", "apple"))

# a = "papaya papaya papaya"
# print(a.replace("papaya", "apple", 1))

# a = "prakash"
# print("prakash" in a)
# print("pRakash" in a)
# print("pRakash" in a.lower())

# a = "aa"
# print(a==a)
# print(a!=a)


# a = "5"
# b = "5"
# print(a<=b)
# print(a>=b)
# print(a<b)
# print(a>b)

# a = "aB"
# b = "Ab"
# print("aB" > "Ab")

# a = "aB"
# b = "ab"
# print("aB" > "ab")

# a,b=map(int,input("Enter two numbers: ").split())
# print(a,b)
# print(a,b, type(a), type(b))

# first_name, last_name = input("Enter your first name and last name: ").split()
# print( "first name :", first_name, "last name :", last_name)

# name = input("Enter student name: ")
# age = int(input("Enter age: "))
# height = float(input("Enter height: "))
# city = input("Enter city: ")


# print("\n--- Student Information ---")
# print(f"Name: {name}")
# print(f"Age: {age}")
# print(f"Height: {height:.2f}")
# print(f"City: {city}")


# a=(input("Enter a birth date: "))
# b=(input("Enter a birth month: "))
# c=(input("Enter a birth year: "))
# print("Birth date is: ", a, b, c,sep="/")


# number=int(input("Enter a number: "))
# if number%2==0:
#     print("Even number")

# if number%2==1:
#     print("Odd number")


# is_indian_army=input("are you indian army ? Yes or No:")
# if is_indian_army=="yes":
#     age= input("Enter you age:")
#     if age>="18":
#         print("you're allowed to form:")
#     if age<="18":
#         print("you're noy allowed to form:")
# if is_indian_army=="no":
#     print("you're not allowed to form:")


# is_indian_army=input("are you indian army ? Yes or No:")
# if is_indian_army=="no":
#     age= input("Enter you age:")

# else :
#     print("Enter you not age:")

# a1= int(input("Enter your first letter:"))
# a2= int(input("Enter your secend letter:"))
# number= int(input("Enter your number:"))
# if number ==10:
#     print((a1+a2),"right")
# elif number==12:
#     print((a2-a1),"kam")
# elif number==100:
#     print((a2*a1),"nagaur")
# elif number==200:
#     print((a1/a2),"mjmj")
# else:
#     print("prakash")

# number = int(input("Enter your Table number:"))
# for i in range(1,11):
#     print(3*i)

# Name = input("Enter Your a staring:").strip().lower()   
# length = len(Name)
# sum = ""
# for Number in range(length-1,-1,-1):
#     sum = sum + Name[Number]
#     print(sum)

# Name = input("Enter Your a staring:").strip().lower()   
# length = len(Name)
# sum = ""
# for Number in range(length-1,-1,-1):
#     sum = sum + Name[Number]
# print(sum)

# Name = input("Enter Your a staring:").strip().lower()   
# length = len(Name)
# sum = ""
# for Number in range(length-1,-1,-1):
#     sum = sum + Name[Number]
# if Name==sum:
#     print("yes")
# else:
#     print("no")

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if a >= b and a >= c:
#     print("Largest:", a)
# elif b >= a and b >= c:
#     print("Largest:", b)
# else:
#     print("Largest:", c)

# age = int(input("Enter age: "))

# if age >= 18:
#     print("Eligible for voting")
# else:
#     print("Not eligible for voting")

# num = int(input("Enter number: "))
# square = num * num
# print("Square:", square)

# num = int(input("Enter number: "))
# cube = num * num * num
# print("Cube:", cube)

# marks = int(input("Enter marks: "))
# if marks >= 90:
#     print("Grade A")
# elif marks >= 75:
#     print("Grade B")
# elif marks >= 60:
#     print("Grade C")
# elif marks >= 40:
#     print("Grade D")
# else:
#     print("Fail")

# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# op = input("Enter operator (+, -, *, /): ")

# if op == "+":
#     print(a + b)
# elif op == "-":
#     print(a - b)
# elif op == "*":
#     print(a * b)
# elif op == "/":
#     print(a / b)
# else:
#     print("Invalid operator")

# year = int(input("Enter year: "))
# if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
#     print("Leap Year")
# else:
#     print("Not a Leap Year")


# amount = float(input("Enter purchase amount: "))
# if amount < 500:
#     discount = 0
# elif amount < 1000:
#     discount = 5
# elif amount < 2000:
#     discount = 10
# else:
#     discount = 20
# discount_amount = amount * discount / 100
# final_amount = amount - discount_amount
# print("Discount:", discount_amount)
# print("Final Amount:", final_amount)

# x = input("Enter your string:")
# print(x[::-1])

# n = input("Enter your number:")
# for i in range(2, n+1, 2):
#     print(i)

# for i in range(2, 21, 2):
#     print(i)

# n = int(input("Enter your Number:"))
# total = 0
# for i in range(1, n+1):
#     total += i
# print(total)

# n = int(input("Enter your Number:"))
# count = 0
# for i in range(1,n+1):
#     count = count+i
# print("Total Number is Sum count:", count)

# n = 5
# for i in range(n):
#     for j in range(n):
#         if i == 0 or i == n-1 or j == 0 or j == j-1:
#             print('*', end='')
#         else:
#             print(' ', end='')
# print()

# n = 5
# for i in range(1, n+1):
#     print(''*(n-i)+'*'*(2*i-1))
# for i in range(n-1, 0, -1):
#     print(''*(n-i)+'*'*(2*i-1))

# n = 5
# for i in range(1, n+1):
#     print('* ' * i)
# for i in range(n-1, 0, -1):
#     print('* ' * i)

# for row in range(4):
#     for column in range(4):
#         print("*", end="")
#     print()

# for row in range(4):
#     print("*"*4)

# n = 4
# for i in range(1, 5):
#     print(''*(i)+'*'*(1*i))
# print("")

# for row in range(4):
#     for column in range(row+1):
#         print("*", end="")
#     print()

# for i in range(7, 71, 7):
#     print(i)

# for row in range(10):
#     for column in range(8):
#         print((row+1)*(column+1), end="\t")
#     print()

# for i in range(1,5):
#     for j in range(i,5):
#         print("*", end=" ")
#     print()

# for i in range(1,6):
#     for j in range(1,6-i):
#         print(" ", end="")
#     for i in range(1,i+1):
#         print("*", end="")
#     print("")

# for i in range(6, 0, -1):
#     for j in range(6 - i):
#         print(" ", end="")
#     for k in range(i):
#         print("*", end="")
#     print()


# for i in range(1, 5):
#     for j in range(5 - i):
#         print("  ", end="")
#     for k in range(2 * i - 1):
#         print("* ", end="")
#     print()

# for i in range(4, 0, -1):
#     for j in range(4 - i):
#         print("  ", end="")
#     for k in range(2 * i - 1):
#         print("* ", end="")
#     print()

# for i in range(5):
#     for j in range(5):
#         if i == 0 or i == 4 or j == 0 or j == 4:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# for i in range(1, 6):
#     for j in range(1, i + 1):
#         if j == 1 or j == i or i == 5:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# for i in range(1, 4):
#     print(" " * (3 - i) + "*" * (2 * i - 1))
# for i in range(2, 0, -1):
#     print(" " * (3 - i) + "*" * (2 * i - 1))

# n = 5
# for i in range(1, n + 1):
#     print("*" * i + " " * (2 * (n - i)) + "*" * i)
# for i in range(n - 1, 0, -1):
#     print("*" * i + " " * (2 * (n - i)) + "*" * i)

# n = 5
# for i in range(n):
#     for j in range(n):
#         if i == j or i + j == n - 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# n = 3
# for i in range(1, n + 1):
#     for j in range(1, 2 * n):
#         if j == n - i + 1 or j == n + i - 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()
# for i in range(n - 1, 0, -1):
#     for j in range(1, 2 * n):
#         if j == n - i + 1 or j == n + i - 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# n = 5
# for i in range(n):
#     for j in range(2 * n - 1):
#         if i == 0 or j == i or j == 2 * n - 2 - i:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# n = 5
# for i in range(n, 0, -1):
#     print(" " * (n - i) + "*" * i)
# for i in range(2, n + 1):
#     print(" " * (n - i) + "*" * i)

# rows = 4
# cols = 7
# for i in range(rows):
#     for j in range(cols):
#         if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()



# total = 0
# Pass = True
# grade = ""
# for i in range(6):
#     marks = int(input("Enter Your Marks;"))
#     total+=marks
#     if marks>35:
#         Pass = False
#     if Pass:
#         percentage = total/5
#     elif Pass>=90:
#         print("A+")
#     elif Pass>=81:
#         print("A")
#     elif Pass>=70:
#         print("B")
#     elif Pass>=60:
#         print("C")
#     elif Pass>=50:
#         print("D")
#     else:
#         print("E")    
# if Pass ==True:
#     print(total,percentage,grade)
#     print("Pass")
# else:
#     print("Fail")



        
# for i in range(5):
#     for j in range(5):
#         print("*",end="")
#     print()

# for i in range(6):
#     for j in range(i):
#         print("*", end="")
#     print()    

# i = 1
# while i <= 5:
#     j = 1
#     while j <= i:
#         print("*", end="")
#         j += 1
#     print()
#     i += 1

# for i in range(5, 0, -1):
#     for j in range(i):
#         print("*", end="")
#     print()

# n = 5
# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
#     for k in range(2 * i - 1):
#         print("*", end="")
#     print()

# n = 5
# for i in range(1, n + 1):
#     for j in range(n - i):
#         print("  ", end="")
#     for k in range(2 * i - 1):
#         print("*", end=" ")
#     print()

# n = 5
# for i in range(1, n + 1):
#     for j in range(n - i):
#         print("", end="")
#     for k in range(2 * i - 1):
#         print("*", end=" ")
#     print()

# n = 5
# for i in range(n, 0,-1):
#     for j in range(n - i):
#         print(" ", end="")
#     for k in range(2 * i - 1):
#         print("*", end="")
#     print()


# n = 3
# for i in range(1, n + 1):
#     print(" " * (n - i) + "*" * (2 * i - 1))
# for i in range(n - 1, 0, -1):
#     print(" " * (n - i) + "*" * (2 * i - 1)) 


# n = 5
# for i in range(n):
#     for j in range(n):
#         if (i == 0 or i == n - 1
#             or j == 0 or j == n - 1):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# n = 5
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         if j == 1 or j == i or i == n:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# n = 5
# for i in range(n):
#     for j in range(n):
#         if i == j or i + j == n - 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# n = 3
# for i in range(n, 0, -1):
#     print(" " * (n - i) + "*" * (2 * i - 1))
# for i in range(2, n + 1):
#     print(" " * (n - i) + "*" * (2 * i - 1))


# n = 4
# for i in range(1, n + 1):
#     print("*" * i + " " * (2 * (n - i)) + "*" * i)
# for i in range(n - 1, 0, -1):
#     print("*" * i + " " * (2 * (n - i)) + "*" * i)


# Number = int(input("Enter Your Number:"))
# if Number>0:
#     if Number**2:
#         print("+ve")
# elif Number<0:
#     print("Number",("-ve"))
# else:
#     print("Number",("Errer"))


# n = 5
# for i in range(n):
#     for j in range(n):
#         if (i == 0 or i == n - 1
#             or j == 0 or j == n - 1):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# for i in range(1,6):
#     for j in range(2):
#         print("*       ", end="")
#     print()
# for i in range(5):
#     print("* ", end="")
# print()

# for i in range(4):
#     for j in range(2):
#         print("*      ",end=" ")
#     print()
# for i in range(5):
#     print("* ",end="")
# print()


# i = 2
# while i<=20:
#     print(i)
#     i +=2


# i = 1
# while i<=20:
#     if i%2==0:
#         print(i)
    



# str = input("Enter your string => ")
# rstr =""
# i = len(str) - 1
# while i >= 0:
#     rstr = rstr + str[i]
#     i = i-1
# if str == rstr:
#     print("string is True")
# else:
#     print("string is False")
 


# i = 1
# while i<=5:
#     j = 1
#     while j<=i:
#         print(i, end="")
#         j = j+1
#     print()
#     i +=1






# i=1
# while i<6:
#     j=1
#     while j<i+1:
#         print(j,end="")
#         j+=1
#     k=1
#     while k<11-i*2:
#         if i<5:
#             print(" ",end="")  
#         k+=1
#     p=1     
#     while p<i+1:
#         print(i-p+1,end="")
#         p+=1 
#     i+=1
#     print()


# i=1
# while i<6:
#     print(" "*(5-i),end="")
#     j=1
#     while j<i+1:
#         print(j,end="")
#         j+=1
#     k=1
#     while k<i:
#         print(i-k,end="")  
#         k+=1      
#     i+=1
#     print()
# i=1
# while i<5:
#     print(" "*(i),end="")
#     j=1
#     while j<5-i+1:
#         print(j,end="")
#         j+=1
#     k=1
#     while k<5-i:
#         print(5-k-i,end="")  
#         k+=1      
#     i+=1
#     print()


# i=1
# while i<6:
#     j=1
#     while j<i+1:
#         print(j,end="")
#         j+=1
#     k=1
#     while k<i:
#         if i>1:
#             print(i-k,end="")   
#         k+=1     
#     i+=1
#     print()

# i = 1
# while i <= 5:
#     j = 1
#     while j <= i:
#         print(j, end="")
#         j = j + 1
#     print()
#     i+=1
# i = i - 2
# while i >= 1:
#     j = 1
#     while j <= i:
#         print(j, end="")
#         j = j + 1
#     print()
#     i-=1



# i = 1
# while i <= 5:
#     j = 1
#     while j <= i:
#         print(i, end="")
#         j = j + 1
#     print()
#     i+=1
# i = i - 2
# while i >= 1:
#     j = 1
#     while j <= i:
#         print(i, end="")
#         j = j + 1
#     print()
#     i-=1


# string2 = input("Enter Your String =>")
# i = 0
# j = len(string2)-1
# p = True
# while i<j:
#     if string2[i] == string2[j]:
#         i += 1
#         j -= 1
#     else:
#         p = False
#         i = j
# if p:
#     print("string is =>, True")
# else:
#     print("string is =>, False")


# N = int(input("Enter Your Number =>"))
# while N > 0:
#     digit = N % 10
#     print(digit, end="  ")
#     N = N // 10

# number = int(input("Enter a number: "))


# reverse = 0
# while number > 0:
#     digit = number % 10
#     reverse = reverse * 10 + digit
#     number = number // 10

# print("Reverse:", reverse)

# i = 1

# while i <= 5:
#     print(i)
#     i+=1

# row = 1
# while row <= 3:
#     column = 1
#     print("*", end=" ")
#     while column <= 4:
#         print("*", end="")
#         column = column + 1

#     print()
#     row = row + 1

# Str = input("Enter Your Str =>")
# Str1 = ""
# for chr in Str:
#     if chr in "0123456789":
#         Str1 = Str1+""
#     else:
#         Str1 = Str1 + chr
# print(Str1)


# String = input("Enter Your String =>")
# C = 0
# for i in String:
#     if chr(97) <= i <= chr(122):
#         print(i, end="")
#         C+=1
#     print(" The Tota Lowercase Count", C)


# Number = input("Enter Your Number =>")
# C = 0
# for i in Number:
#     if Number:
#         print(i, end="")
#         C = C + 1
#     print(" The Tota Lowercase Count", C)


# Number1 = int(input("Enter Your Number1 =>"))
# Number2 = int(input("Enter Your Number2 =>"))
# Choice = int(input("Enter Your Choice => 1.Addition 2.Subtraction 3.Multiplication 4.Division 5.Modulus =>"))
# match Choice:
#     case 1:
#         print(Number1 + Number2)
#     case 2:
#         print(Number1 - Number2)
#     case 3:
#         print(Number1 * Number2)
#     case 4:
#         print(Number1 / Number2)
#     case _:
#         print(Number1 % Number2)


# Number1 = int(input("Enter Your Number1 =>"))
# Number2 = int(input("Enter Your Number2 =>"))
# Choice = int(input("Enter Your Choice => 1.Addition 2.Subtraction 3.Multiplication 4.Division 5.Modulus 6.Exit =>"))
# while Choice != 6:
#     match Choice:
#         case 1:
#             print(Number1 + Number2)
#         case 2:
#             print(Number1 - Number2)
#         case 3:
#             print(Number1 * Number2)
#         case 4:
#             print(Number1 / Number2)
#         case _:
#             print(Number1 % Number2)
#     print()
#     Choice+=1


# n = int(input("Enter your Number =>"))
# match True:
#     case 1:
#         if n% 2==0:
#             print("Even Number")
#         else:
#             print("Odd Number")
#     case 2:
#         for i in range(2, n):
#             if n % i == 0:
#                 print("Prime Number")
#             else:
#                 print("Not Prime Number")
#     case _:
#         print("Invalid Number")


# n = 5
# for i in range(n, 0, -1):
#     print("* " * i)


# day = 8
# match day:
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case _:
#         print("Invalid Day")


# marks = int(input("Enter Your Marks =>"))
# match marks:
#     case marks if marks >= 100:
#         print("A")
#     case marks if marks >= 90:
#         print("B")
#     case marks if marks >= 80:
#         print("C")
#     case marks if marks >= 70:
#         print("D")
#     case _:
#         print("Fail")


# gas = input("Enter Your Gas => ")
# match gas:
#     case "I gas":
#         Type = input("Enter booking Type => ")
#         match Type:
#             case "online":
#                 print("I online booking")
#             case "phone":
#                 print("I phone booking")
#             case _:
#                 print("Invalid Type")

#     case "B gas":
#         Type = input("Enter booking Type => ")
#         match Type:
#             case "online":
#                 print("B online booking")
#             case "phone":
#                 print("B phone booking")
#             case _:
#                 print("Invalid Type")

#     case "hp gas":
#         Type = input("Enter booking Type => ")
#         match Type:
#             case "online":
#                 print("HP Gas online booking")
#             case "phone":
#                 print("HP Gas phone booking")
#             case _:
#                 print("Invalid Type")

#     case _:
#         print("Invalid gas company")



# day = int(input("Enter day: "))

# match day:
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case 4:
#         print("Thursday")
#     case 5:
#         print("Friday")
#     case _:
#         print("Weekend or Invalid")

# choice = 2

# match choice:
#     case 1:
#         print("First")
#         print("Option")
#     case 2:
#         print("Second")
#         print("Option")
#     case _:
#         print("Invalid")


# is_user=input("Is user have connection of lpg>>>YES/NO").lower().strip()
# match is_user:
#     case "yes":
#         print("user have connection exist:---")
#         can_refill=input("Is user can need refill>>>YES/NO").lower().strip()
#         match can_refill:
#             case "yes":
#                 print("user wnat to refill the gas---")
#                 user_number=int(input("enter your resiteerd mobile number"))
#                 otp=int(input("enter the sended otp on massage"))
#                 stored_number=1234567890
#                 match user_number:
#                     case user_number if user_number==stored_number and otp==1234:
#                         print("Booking in progress ")
#                         is_confirm=input("can want to confirm the booking >>>yes/no").lower().strip()
#                         match is_confirm:
#                             case x if x=="yes":
#                                 print("Booking confirmed succesfully!!!!!!!")
#                                 payment_method=int(input("enter your payment mathod\n1=online\n2=case\n>>>>"))
#                                 match payment_method:
#                                     case 1 | 2:
#                                         print("Payment succesfully:")
#                                         is_delivery=int(input("enter is the delivory or not \n1=deliveryed\n2=not delivred\n>>>"))
#                                         match is_delivery:
#                                             case 1:
#                                                 print("Succesfully delivered to user:")
#                                                 rating=int(input("enter teh rating regard to delivery\n5=better\n4=best\n3=good\n2=need improvment\n1=wrost"))
#                                                 match rating:
#                                                     case 5:
#                                                         print("better")
#                                                     case 4:
#                                                         print("best")
#                                                     case 3:
#                                                         print("good")
#                                                     case 2:
#                                                         print("need improvment")
#                                                     case 1:
#                                                         print("wrost")
#                                                     case _:
#                                                         print("Invalid input")
#                                             case 2:
#                                                 print("not delivered to user:")
#                                     case _:
#                                         print("invalid choice")
                                        

#                             case x if x=="no":
#                                 print("Booking are cancled by user..")
#                             case _:
#                                 print("invalid input")


# number = 0

# match number:
#     case x if x > 0:
#         print("Positive")
#     case x if x < 0:
#         print("Negative")
#     case 0:
#         print("Zero")


# number = -5
# match number:
#     case x if x > 0:
#         print("Positive")
#     case x if x < 0:
#         print("Negative")
#     case 0:
#         print("Zero")


# marks = 55
# match marks:
#     case x if x >= 90:
#         print("A")
#     case x if x >= 75:
#         print("B")
#     case x if x >= 60:
#         print("C")
#     case x if x >= 40:
#         print("D")
#     case _:
#         print("Fail")



# marks = 85
# match marks:
#     case x if x >= 90:
#         print("A")
#     case x if x >= 75:
#         print("B")
#     case x if x >= 60:
#         print("C")
#     case _:
#         print("Fail")



# command = "pause"
# choice = 2
# match command:
#     case "start":
#         print("Starting")

#     case "pause":
#         match choice:
#             case 1:
#                 print("Pause Music")
#             case 2:
#                 print("Pause Video")
#             case _:
#                 print("Invalid Pause Choice")

#     case "stop":
#         print("Stopping")

#     case _:
#         print("Unknown Command")



# day = 6
# match day:
#     case 1 | 2 | 3 | 4 | 5:
#         print("Working Day")
#     case 6 | 7:
#         print("Holiday")
#     case _:
#         print("Invalid Day")



# choice = 3
# age = 17
# match choice:
#     case 1:
#         if age >= 18:
#             print("Adult")
#         else:
#             print("Minor")

#     case 2:
#         print("Option 2")

#     case 3:
#         if age >= 18:
#             print("Allowed")
#         else:
#             print("Not Allowed")

#     case _:
#         print("Invalid")


# for i in range(6):
#     for j in range(7):
#         if (i == 0 and j%3 !=0) or (i == 1 and j%3==0) or (i-j == 2) or (i+j == 8):
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()



# str = input("Enter Your String =>").strip().lower()
# i = 0
# p = True
# for chr in str:
#     if chr == "o":
#         print("Found")
#         i+=1
#         break
# else:
#     print("Not Found")



# str = input("Enter Your String =>").strip().lower()
# p = True
# T = 0
# for i in range(0,len(str)):
#     T = T+1
#     if str[i] == "o":
#         p = False
#         print("Found")
#         break
# print(T)
# if p:
#     print("Not Found")

# string = "abcd"
# r = string[-1]  
# for i in range(len(string) - 1):
#     r += string[i]
# print(r) 


# string2 = input("Enter Your String =>")
# i = 0
# j = len(string2)-1
# p = True
# while i<j:
#     if string2[i] == string2[j]:
#         i += 1 
#         4
#         j -= 1
#     else:
#         p = False
#         i = j
# if p:
#     print("string is =>, True")
# else:
#     print("string is =>, False")


# for i in range(1, 11):
#     if i == 6:
#         break
#     print(i)


# numbers = [10, 20, 30, 40, 50]
# for num in numbers:
#     if num == 30:
#         print("Found")
#         break


# num = int(input("Enter Your Number => "))
# while num:
#     if num == 0:
#         break

     
# for i in range(1, 100):
#     if i%17 == 0:
#         break
#     print(i)


# i = 1
# while i <= 5:
#     if i == 3:
#         i += 1
#         continue

#     print(i)
#     i += 1 

# for i in range(2, 8, 2):
#     print(i)
#     if i == 4:
#         break
#     print("Hello")
# print("After loop")

# for i in range(1, 4):
#     if i == 2:
#         pass
#         print("Inside if")
#     print("Outside if", i)


# for i in range(5):
#     pass

# x = 10
# if x > 5:
#     pass
# print("Program finished")

# for i in range(1, 6):
#     if i == 3:
#         continue
# else:
#     print("Loop completed")






# for i in range(1,21):
#     if i == 20:
#         continue
#     print(i)


# numbers = [10, -2, 30, -5, 40, -8]
# for num in numbers:
#     if num<0:
#         continue
#     print(num)

# for i in range(1,20):
#     if i%3 == 0:
#         continue
#     print(i)

# numbers = [5, 12, 8, 21, 30, 7]
# for num in numbers:
#     if num<10:
#         continue
#     print(num)

# for i in range(1, 6):
#     if i == 3:
#         break
#     print(i) 


# i = 1
# while i <= 5:
#     if i == 3:
#         i += 1
#         continue
#     i += 1
  

# i = 1

# while i <= 5:
#     if i == 3:
#         continue

#     print(i)
#     i += 1


# for i in range(1, 5):
#     if i == 2:
#         pass
#     elif i == 3:
#         continue
#     elif i == 4:
#         break

#     print(i)


# for i in range(1, 6):
#     if i == 3:
#         break
# else:
#     print("Done")



# while True:
#     number = int(input("Enter Your number => "))
#     if number == 0:
#         break
#     if number < 0:
#         continue
#     print(number)


# numbers = [12, 5, -4, 18, 0, 25, 30]
# for number in numbers:
#     if number < 0:
#         continue
#     if number == 0:
#         break
#     print(number)

# numbers = [10, 20, 30, 40, 50]
# Hint = 60
# for number in numbers:
#     if number == Hint:
#         print("Number found")
#         break
# else:
#     print("Number not found")

# for i in range(1, 5):
#     if i == 1:
#         break
#     print(i)

# print("End")


# for i in range(1, 7):
#     print(i)
#     if i == 4:
#         break
# print("Finished")

# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)

# for i in range(1, 5):
#     if i == 2:
#         pass
#     print(i)

# for i in range(3):
#     print("Python")
# else:
#     print("Done")

# for i in range(1, 5):
#     print("A", i)
#     if i == 3:
#         break
#     print("B", i)

# for i in range(1, 5):
#     if i == 2:
#         continue
#     print("Value:", i)
#     print("Next line")

# for i in range(1, 4):
#     if i == 2:
#         pass
#         print("Inside if")
#     print("Outside if", i)


# for i in range(2, 8, 2):
#     print(i)
#     if i == 4:
#         break
#     print("Hello")

# print("After loop")

# for i in range(1, 5):
#     print("Start", i)
#     if i == 3:
#         continue
#     print("End", i)

# for i in range(2, 5):
#     print(i)
# else:
#     print("Loop completed")

# for i in range(1, 6):
#     if i == 4:
#         break
#     print(i)
# else:
#     print("Completed")
# print("Program end")

# for i in range(1, 5):
#     if i % 2 == 0:
#         continue
#     print(i)
# else:
# #     print("Completed")

# for i in range(5, 5):
#     print(i)
# else:
#     print("Else executed")


# for letter in "CODE":
#     print(letter)
#     if letter == "D":
#         break
# else:
#     print("All letters checked")

# for i in range(1, 4):
#     if i == 2:
#         pass
#     print(i)
# else:
#     print("Finished normally")

# word = "banana"

# for ch in word:
#     if ch == "n":
#         print("Found")
#         break
# else:
#     print("Not found")

# word = "apple"

# for ch in word:
#     if ch == "z":
#         print("Found")
#         break
# else:
#     print("Not found")

# for ch in "education":
#     if ch in "aeiou":
#         continue
#     print(ch, end="")
# print()

# for ch in "programming":
#     if ch == "g":
#         break
#     print(ch, end="-")

# for ch in "computer":
#     if ch == "o":
#         continue
#     if ch == "t":
#         break
#     print(ch, end="")

# for ch in "cat":
#     if ch == "a":
#         pass
#     print(ch.upper(), end=" ")

# n = 1
# while n <= 5:
#     print(n)
#     if n == 3:
#         break
#     n += 1
# print("Stopped")

# n = 0

# while n < 5:
#     n += 1
#     if n == 3:
#         continue
#     print(n)

# n = 1

# while n <= 5:
#     if n == 2:
#         n += 1
#         continue
#     print(n)
#     n += 1

# n = 1

# while n <= 4:
#     if n == 3:
#         break
#     print(n)
#     n += 1

# print(n)

# for row in range(1, 4):
#     for col in range(1, 5):
#         if col == 3:
#             break
#         print(row, col)

# for row in range(1, 3):
#     for col in range(1, 4):
#         if col == 2:
#             continue
#         print(row, col)

# for i in range(1, 4):
#     print("Outer", i)
#     for j in range(1, 4):
#         if j == 2:
#             break
#         print("Inner", j)

# for i in range(1, 4):
#     for j in range(1, 4):
#         if j == 2:
#             break
#         print(i, j)
#     else:
#         print("Inner else", i)

# for i in range(1, 3):
#     for j in range(1, 4):
#         if j == 2:
#             continue
#         print(i, j)
#     else:
#         print("Inner loop complete")

# for i in range(1, 7):
#     if i == 2:
#         continue
#     if i == 5:
#         break
#     print(i)
# else:
#     print("Loop else")
# print("End")

# for i in range(1, 5):
#     if i == 3:
#         pass
#     else:
#         print("Else block", i)
#     print("Number", i)

# for i in range(1, 5):
#     print("X", end="")
#     if i == 2:
#         continue
#     print("Y", end="")
# print("Z")

# for i in range(1, 5):
#     if i == 2:
#         pass
#     elif i == 3:
#         continue
#     elif i == 4:
#         break
#     print(i)
# else:
#     print("Completed")
# print("Outside")

# string = input("Enter Your string => ")
# target = input("Enter target character => ")
# for ch in string:
#     print(ch, end=" ")
#     if ch == target:
#         break

# Number = int(input("Enter Your Number =>"))
# for num in Number:
#     if num < 0:
#         break
#     print(num, end=" ")



# numbers = list(map(int, input().split()))

# for num in numbers:
#     if num < 0:
#         break
#     print(num, end=" ")

# string = input("Enter Your string => ")
# target = input("Enter Your target => ")
# for word in string.split():
#     if word == target:
#         print("Found")
#         break
# else:
#     print("Not found")


# N = int(input("Enter Your Number => "))
# for i in range(1, N + 1):
#     if i % 3 == 0:
#         continue
#     print(i, end=" ")

# string = input("Enter Your string => ")
# target = input("Enter Your Target => ")
# for ch in string:
#     if ch == target:
#         continue
#     print(ch, end="")








# def function_name():
#     # function_code
# function_name()


# def add():
#     a = 10
#     b = 20
#     print("The Total Add =>", a + b)
# add()


# def even_or_odd(number):
#     if number % 2 == 0:
#         print("Even")
#     else:
#         print("Odd")
# number = int(input("Enter Your Number =>"))
# even_or_odd(number)


# def print_stars():
#     print("    *     ")
#     print("   * *   ")
#     print("  * * *  ")
#     print(" * * * * ")
#     print("* * * * *")
# print_stars()


# def add():
#     a = 10
#     b = 20
#     print("The Total Add =>", a + b)
#     print("The Total Add =>", a - b)
#     print("The Total Add =>", a * b)
#     print("The Total Add =>", a / b)
#     print("The Total Add =>", a % b)
#     print("The Total Add =>", a ** b)
#     print("The Total Add =>", a // b)
# add()


# def add():
#    a = 2
#    if a%2 == 0:
#       print("Even")
#    else:
#         print("odd")
# add()


# greet()
# def greet():
#     print("Hello")


# def stars():
#     for i in range(1, 6):
#         print(" " * (5 - i) + "* " * i)
# stars()


# def stars():
#     for i in range(1, 6):
#         print(" " * (5 - i) + "* " * i)
#     for i in range(5, 0, -1):
#         print(" " * (5 - i) + "* " * i)
# stars()

# string = input("Enter Your string => ")
# count = 0
# for ch in string.lower():
#     if ch in "aeiou":
#         continue
#     count += 1
# print("Total Number => ", count)

# N = list(map(int ,input("Enter Your Numbers => ").split()))
# target = int(input("Enter Your target => "))
# for num in N:
#     if num == target:
#         print("Found")
#         break
# else:
#     print("Not found")

# string = input("Enter Your string => ")
# target = input("Enter Your character => ")

# for ch in string:
#     if ch == target:
#         print("Character exists")
#         break
# else:
#     print("Character missing")

# for x in range(3):
#     continue
# else:
#     print("A")

# for x in range(3):
#     break
# else:
#     print("B")

# N = list(map(int, input("Enter Your Numbers => ").split()))
# target = int(input("Enter Your target = >"))
# for num in N:
#     if num < 0:
#         continue

#     if num == target:
#         print("Target found")
#         break
# else:
#     print("Target not found")


# def even_or_odd(number):
#     if number % 2 == 0:
#         print("Even")
#     else:
#         print("Odd")

# number = int(input("Enter Your Number =>"))
# even_or_odd(number)


# a=5
# b=10
# c=20
# def add(a,b):
#     c=a+b
#     return c
# def sub(a,b):
#     return a-b
# def mul(a,b):
#     return a*b
# result=sub(add(a,b),c)
# print(result)
# print(mul(sub(add(a,b),c),a))
# print(mul(sub(a,b),add(b,c)))


# def double(num):
#     return num * 2
# def add_five(num):
#     return num + 10
# result = add_five(double(20))
# print(result)

# def describe(name, age, city):
#     print(name, age, city)

# describe("Asha","21", city="Pune")

# def show(a, b=5):
#     print(a, b)

# show(10)
# show(10, 20)
# show(a=7, b=3)

# def total(a, b, c=10):
#     return a + b + c

# print(total(1, c=3, b=2))

# n = int(input("Enter Your Number => "))
# for i in range(1, n + 1):
#     for j in range(1, n + 2):
#         print("*", end="")
#     print()

# def show_rules():
#     print("Best One Classroom Rules.")
#     print("Best Two Classroom Rules..")
#     print("Best Therr Classroom Rules..")
# show_rules()


# def show_square():
#     print("****")
#     print("****")
#     print("****")
#     print("****")
# show_square()


# def show_menu():
#     print("Prakash")
#     print("Prajapat")
#     print("Dev")
# show_menu()
# show_menu()


# def morning_message():
#     print("Good morning")
# def evening_message():
#     print("Good evening")
# evening_message()
# morning_message()

# def show_student_card():
#     print("Student Card => ")
#     print("Student Name => ")
#     print("Roll Number => ")
# show_student_card()

# def print_numbers():
#     print(1)
#     print(2)
#     print(3)
#     print(4)
#     print(5)
# print_numbers()
# print_numbers()

# def show_pattern():
#     print("*")
#     print("**")
#     print("***")
# show_pattern()
# show_pattern()

# def show_header():
#     print("Day Report")
# def show_body():
#     print("Week End Report")
# def show_footer():
#     print("End of report")
# show_header()
# show_body()
# show_footer()


# def show_separator():
#     print("====================")
# print("Day Report")
# print("Week End Report.")
# show_separator()
# print("End of report")


# def show_table_heading():
#     print("Name", "Roll Number", "Grade", sep="\t")
# show_table_heading()
# print("Prakash Prajapat", "112603", "A", sep="\t")
# print("Dev", "102", "B", sep="\t")

# def print_stars():
#     print("*****")
# print_stars()
# print_stars()
# print_stars()
# print_stars()

# def show_welcome():
#     print("Welcome to Python")
#     print("Course => Python Programming")
# show_welcome()

# def show_help():
#     print("Welcome to Simple Calculator")
#     print("1. Addition (+)")
#     print("2. Subtraction (-)")
#     print("3. Multiplication (*)")
#     print("4. Division (/)")
#     print("5. Modulus (%)")
#     print("6. Power (**)")
#     print("7. Floor Division (//)")
# def add():
#     a = 10
#     b = 20
#     print("The Total Add =>", a + b)
#     print("The Total Subtract =>", a - b)
#     print("The Total Multiply =>", a * b)
#     print("The Total Divide =>", a / b)
#     print("The Total Modulus =>", a % b)
#     print("The Total Power =>", a ** b)
#     print("The Total Floor Division =>", a // b)

# show_help()

# print("\n----- Calculator Menu -----")
# add()

# def print_opening():
#     print("===== Welcome =====")
# def print_closing():
#     print("===================")
# print_opening()
# print("Item: Notebook")
# print("Price => Rs. 50")
# print_closing()

# def print_box():
#     print("***********************")
#     print("*  Welcome TO Nagaur  *")
#     print("***********************")
# print_box()
# print_box()

# def show_title():
#     print("===== Kamdhenu Nagaur =====")
# def show_menu():
#     print("1. Add student")
#     print("2. View students")
#     print("3. Exit")
# def show_closing_message():
#     print("--> Thank you Kamdhenu Nagaur All Student")
# show_title()
# show_menu()
# show_closing_message()

# def greet(name):
#     print("Hello,", name)
# greet("Prakash")

# def calculate(a, b):
#     return a + b, a - b, a * b, a / b
# sum, difference, product,quotient = calculate(300, 7)
# print("Sum =>", sum)
# print("Difference =>", difference)
# print("Product =>", product)
# print("Quotient =>", quotient)


# def count_digits(number):
#     if number == 0:
#         return 1
#     count = 0
#     while number > 0:
#         count += 1
#         number //= 10
#     return count
# print(count_digits(12345)) 
# print(count_digits(0))      


# def classify_number(number):
#     if number > 0:
#         return "Positive"
#     elif number < 0:
#         return "Negative"
#     else:
#         return "Zero"
# print(classify_number(10))  
# print(classify_number(-3)) 
# print(classify_number(0))   


# def calculate_total(price, quantity=1):
#     return price * quantity
# print(calculate_total(100))      # 100
# print(calculate_total(100, 3))   # 300


# def create_email(username, domain="example.com"):
#     return f"{username}@{domain}"
# print(create_email("PrakashPrajapat"))
# print(create_email("DevPrakash.", "gmail.com"))


# def format_name(first, last, uppercase=False):
#     full_name = first + " " + last
#     if uppercase:
#         return full_name.upper()
#     return full_name
# print(format_name("PrakashDev", "Prajapat"))
# print(format_name("PrakashDev", "Prajapat", True))


# def percentage(marks, total=100):
#     return (marks / total) * 100
# print(percentage(95))
# print(percentage(76, 80))


# def convert_minutes(minutes, seconds_per_minute=60):
#     return minutes * seconds_per_minute
# print(convert_minutes(20))      
# print(convert_minutes(10, 60))


# def bill(item, quantity=1, price=100):
#     return item, quantity * price
# print(bill("Phone => ", 1000, 15))
# print(bill(item="Laptop => ", quantity=100, price=850))


# def calculate_stats(a, b, c):
#     small = min(a, b, c)
#     largest = max(a, b, c)
#     total = a + b + c
#     return small, largest, total
# print(calculate_stats(5, 20, 25))



# def make_sentence(subject, verb, object):
#     sentence = subject + " " + verb + " " + object
#     return sentence
# print(make_sentence(verb = "Dev", object = "Prajapat", subject = "Prakash"))


# def apply_discount(price, discount=0):
#     final_price = price - (price * discount / 100)
#     return final_price
# print(apply_discount(1000, 20))
# print(apply_discount(500))


# def calculate_pay(hours, rate = 200, bonus = 0):
#     return hours * rate + bonus
# print(calculate_pay(24, bonus = 82, rate = 506))
# print(calculate_pay(24, 842, bonus = 506))


# def get_coordinates(x = 0, y = 0):
#     return x, y
# print(get_coordinates())
# print(get_coordinates(y = 5))


# def compare(a, b):
#     if (a > b):
#         result = "A is greater => "
#     elif b > a:
#         result = "B is greater => "
#     else:
#         result = "Equal"
#     diff = a - b
#     if diff < 0:
#         diff = -diff
#     return result, diff
# print(compare(10, 5))


# def convert_temperature(value, scale="C"):
#     if scale == "C":
#         return (value * 9/5) + 32
#     else:
#         return (value - 32) * 5/9
# print(convert_temperature(20))
# print(convert_temperature(85.6, "F"))


# def order_summary(item, quantity=1, price=100, delivery_fee=40):
#     total = item, quantity * price + delivery_fee
#     return total
# print(order_summary("Phone", delivery_fee=15000))


# def show_square():
#     print("****")
#     print("****")
#     print("****")
#     print("****")
# show_square()


# def show_help():
#     print("Welcome to Simple Calculator")
#     print("1. Addition (+)")
#     print("2. Subtraction (-)")
#     print("3. Multiplication (*)")
#     print("4. Division (/)")
#     print("5. Modulus (%)")
#     print("6. Power (**)")
#     print("7. Floor Division (//)")
# def add():
#     a = 10
#     b = 20
#     print("The Total Add =>", a + b)
#     print("The Total Subtract =>", a - b)
#     print("The Total Multiply =>", a * b)
#     print("The Total Divide =>", a / b)
#     print("The Total Modulus =>", a % b)
#     print("The Total Power =>", a ** b)
#     print("The Total Floor Division =>", a // b)
# show_help()
# print("\n----- Calculator Menu -----")
# add()


# def student_report(name, m1, m2, m3):
#     total = m1 + m2 + m3
#     average = total / 3
#     if average >= 40:
#         status = "Pass"
#     else:
#         status = "Fail"
#     return name, total, average, status
# print(student_report("Aman", 70, 80, 90))


# def power(base, exponent):
#     result = 1
#     for i in range(exponent):
#         result *= base
#     return result
# print(power(2, 4))


# def print_box():
#     print("*****")
#     print("*   *")
#     print("*****")
# print_box()


# def result(marks):
#     if marks >= 40:
#         return "Pass"
#     return "Fail"
# print(result(65))


# def student_result(a, b, c):
#     total = a + b + c
#     average = total / 3
#     return total, average
# print(student_result(80, 90, 70))


# def squares(numbers):
#     result = []
#     for n in numbers:
#         result.append(n * n)
#     return result
# print(squares([2, 3, 4]))


# def add(*args):
#     print(args)
# add(10, 20)


# def students(*args):
#     print(args)
# students(("Aman", 18),("Rahul", 19),("Sumit", 18),("Ravi", 20))


# def div(a,b,/,*,c,d):
#     return a / b, c * d
# print(div(10,5, c=15, d=2))
   

# def book(st, de="Nagaur", /, *, passenger, seat="regular"):
#     print(st, "to", de)
#     print("Passenger:", passenger)
#     print("Seat:", seat)
# book("Gujarat", passenger="Ravinder", seat="window")


# def add(*args):
#     print(args)
# add(10,20,30)



# def add(*args):
#     print(args)
# add()


# def add(*args):
#     print(args)
# add(a=10,b=20,c=30)


# def add(a,b,*,c):
#     return a,b,c
# div = (10,20,30,40)
# print(div)


# def show_details(*args,**kwargs):
#     print(kwargs,args)
#     print(type(kwargs))
#     print(type(args))
# show_details(10,20,30,name="Prakash Prajapat", age=20, city="Nagaur", Father_Name="Kailash Ram Prajapat")


# text = "Prakash"
# count = 0
# for char in text:
#     count += 1
# print("Length => ", count)


# text = "Python"
# f = {}
# for ch in text:
#     if ch in f:
#         f[ch] += 1
#     else:
#         f[ch] = 1
# for ch in f:
#     print(ch, "=>", f[ch])

# def count_char(text):
#     for ch in text:
#         if text.index(ch) == text.index(ch):
#             print(ch, "=>", text.count(ch))
# count_char("hello")


# n = int(input("Enter Your Number => "))
# total = 0
# for i in range(1, n+1):
#     total += i
# print(total)


# def calculate_area(length, width):
#     """
#     Calculate the area of a rectangle.

#     Args:
#         length: The rectangle's length.
#         width: The rectangle's width.

#     Returns:
#         The area of the rectangle.
#     """
#     return length * width


# def count_char(str):
#     for ch in str:
#         if str.index(ch) == str.index(ch):
#             print(ch, "=>", str.count(ch))
# count_char("aabbbc")


# str = "aabbbc"
# f = ""
# for ch in str:
#     if ch in f:
#         f[ch] += 1
#     else:
#         f[ch] = 1
# for ch in f:
#     print(ch, "=>", f[ch])

# n = int(input("Enter Your Number => "))
# for i in range(1, n-1):
#     for j in range(1, n + 1):
#         print("*", end="")
#     print()

# # =============================================================================================================================?

# def m_counter():                         # Step-by-step Explanation (Hindi + English)
#     count = 0                            # 1. make_counter() एक outer function है। (It is an outer function.)
#                                          # 2. count = 0 में count variable की initial value 0 store होती है। (It stores the initial value.)
#     def inc():                           # 3. increment() एक inner function है। (It is an inner function.)
#         nonlocal count                   # 4. nonlocal count outer function के count variable को access और modify करने के लिए उपयोग होता है। (It allows us to modify the outer variable.)
#         count += 1                       # 5. count += 1 हर बार count की value में 1 जोड़ता है। (It increases the count by 1.)
#         return count                     # 6. return count updated count की value return करता है। (It returns the updated count.)
#     return inc                           # 7. return increment inner function को return करता है। (It returns the inner function.)
# counter = m_counter()                    # 8. counter = make_counter() में returned inner function counter में store होता है।
# print(counter())                         # 9. print(counter()) पहली बार call करने पर 1 मिलता है।
# print(counter())                         # 10. दूसरी बार call करने पर 2 मिलता है।
# print(counter())                         # 11. तीसरी बार call करने पर 3 मिलता है।


# # =============================================================================================================================?
         
# # count = 0
# # def inc():
# #     global count
# #     count += 1
# #     return count
# # print(inc())

# # ==============================================================================================================================?

# def outer():                         # Step-by-step Explanation
#     name = "Prakash"                 # 1. outer() एक outer function है।
#     def inner():                     # 2. name variable में "Prakash" store है।
#         print(name)                  # 3. inner() एक inner function है।
#     return inner                     # 4. inner() अपने outer function के name variable को access करता है।
# result = outer()                     # 5. return inner inner function को return करता है।
# result()                             # 6. result() call करने पर Prakash print होता है।

# # ==============================================================================================================================?


# clicks = 0
# def inc():
#     global clicks
#     clicks += 1
#     return clicks
# print(inc())
# print(inc())
# print(inc())

# def outer():
#     message = "Prakash Dev"
#     def inner():
#         print(message) 
#     inner()
# outer()

# x = 1
# def outer():
#     x = 2
#     def inner():
#         x = 3
#         print(x)
#     inner()
#     print(x)
# outer()
# print(x)


# x = 10 
# for x in range(1, 4):
#     print(x)
# print("loop => ", x)


# add = 0
# def m_f(n):
#     global add
#     add += n
#     if n== 20:
#         return add
#     return m_f(n+1)
# print(m_f(1))

# def count(n):
#     if n == 0:
#         return
#     print(n)
#     count(n - 1)
# count(2)

# def answer(n):
#     if n == 0:
#         return 0
#     return n + answer(n - 1)
# print(answer(3))


# def countdown(n):
#     if n == 5:
#         return
#     print(n)
#     countdown(n + 1)
# countdown(1)

# def count_up(n):
#     if n == 0:
#         return
#     count_up(n - 1)
#     print(n)
# count_up(4)
# count_up(0)


# def sum_to(n):
#     if n == 0:
#         return 0

#     return n + sum_to(n - 1)

# print(sum_to(5))
# print(sum_to(0))


# def count_up_to(n):
#     if n == 0:
#         return
#     count_up_to(n - 1)
#     print(n)
# count_up_to(4)

# count = 0
# def sum_to(n):
#     global count
#     if n == 0:
#         return 0
#     return n + sum_to(n - 1)
# print(sum_to(5))
# print(sum_to(0)) 

# def factorial(n):
#     if n == 0:
#         return 1
#     return n * factorial(n - 1)
# print(factorial(4))
# print(factorial(0))

# count = 0
# def digit_sum(n):
#     global count
#     if n < 10:
#         return n
#     return n % 10 + digit_sum(n // 10)
# print(digit_sum(583))
# print(digit_sum(7))
# print(digit_sum(0))

# def power(a, n):
#     if n == 0:
#         return 1
#     return a * power(a, n - 1)
# print(power(2, 5))
# print(power(9, 0))
# print(power(3, 1))

# def count_digits(n):
#     if n < 10:
#         return 1
#     return 1 + count_digits(n // 10)
# print(count_digits(5382))
# print(count_digits(6))
# print(count_digits(0))

# def fibonacci(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fibonacci(n - 1) + fibonacci(n - 2)
# print(fibonacci(0))
# print(fibonacci(1))
# print(fibonacci(6))

# def mystery(n):
#     if n <= 1:
#         return n
#     return mystery(n - 1) + mystery(n - 2)
# print(mystery(0))
# print(mystery(1))
# print(mystery(2))
# print(mystery(4))

# count = 0
# def count_up(n):
#     global count
#     if n == 0:
#         return
#     count_up(n - 1)
#     print(n)
# count_up(4)
# count_up(0)

# count = 0
# def factorial(n):
#     global count
#     if n == 0:
#         return 1
#     return n * factorial(n - 1)
# print(factorial(4))
# print(factorial(0))

# def power(a, n):
#     global count
#     if n == 0:
#         return 1
#     return a * power(a, n - 1)
# print(power(2, 5))
# print(power(9, 0))
# print(power(3, 1))

# count = 0
# def fun(n,count):
#     if n == count:
#         return
#     count += 1
#     print(count)
#     fun(n,count)
# fun(4,count)
# fun(0,count)

# def reverse_text(text):
#     if text == "":
#         return ""
#     return text[-1] + reverse_text(text[:len(text)-1])
# print(reverse_text("cat"))  
# print(reverse_text("a"))   
# print(reverse_text(""))

# def mystery(n):
#     if n <= 1:
#         return n
#     return mystery(n - 1) + mystery(n - 2)
# print(mystery(0))
# print(mystery(1))
# print(mystery(2))
# print(mystery(4))


# def stop_at_zero(n):
#     if n == 0:
#         return
#     print(n)
#     stop_at_zero(n - 1)
# stop_at_zero(5)

# def fun(n):
#     if n == 0:
#         return 0
#     return (n // 10 % 10) + fun(n // 100)
# print(fun(583246))

# def count(n):
#     if n == 0:
#         return 0
#     return 1 + count(n // 10)
# print(count(12345))

# def fibonacci(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fibonacci(n - 1) + fibonacci(n - 2)
# print(fibonacci(3))


# m = lambda m:"A"if m>=90 else "B" if m>=75 else "pass" if m>=35 else "Fail"
# print(m(90))
# print(m(80))
# print(m(70))
# print(m(30))

# I = lambda I: "odd" if I%2 == 1 else "Even"
# print("Number is 1 => ",I(1))
# print("Number is 2 => ",I(2))


# def fun(n):
#     if n == 0:
#         return 0
#     return (n // 10 % 10) + fun(n // 100)
# print(fun(583246))


# index = 1
# add = 0
# def add_num(n):
#     global index
#     if n == 0:
#         return 0
#     digit = n % 10
#     if index % 2 == 0:
#         result = digit
#     else:
#         result = 0
#     index += 1
#     return result + add_num(n // 10)
# print(add_num(583246))


# def palindrome(chr):
#     if len(chr) <= 1:
#         return True
#     if chr[0] != chr[-1]:
#         return False
#     return palindrome(chr[1:-1])
# print(palindrome("level"))

# count = 0
# def count_char(s, ch):
#     global count
#     if len(s) == 0:
#         return count
#     if s[0] == ch:
#         count += 1
#     return count_char(s[1:], ch)
# print(count_char("programming", "m"))


# def show(n):
#     if n == 0:
#         return 0
#     show(n - 1)
#     print("Hello")
# show(1)

# def show(n):
#     if n < 2:
#         return
#     show(n - 2)
#     print(n)
# show(10)

# def show(n):
#     if n < 1:
#         return
#     show(n - 1)
#     if n % 2 == 0:
#         print(n)
# show(10)

# def sum(n):
#     if n < 1:
#         return 0
#     if n % 2 == 1:
#         return n + sum(n - 1)
#     return sum(n - 1)
# print(sum(7))

# def digit(nu):
#     if nu < 10:
#         return nu
#     return digit(nu // 10)
# print(digit(5837))  

# add = lambda a: a ** a
# print(add(3))


# check = lambda n: "Even" if n % 2 == 0 else "Odd"
# print(check(7))

# greater = lambda a, b: a if a > b else b
# print(greater(45, 32))

# convert = lambda c: (c * 9/5) + 32
# print(convert(25))

# uppercase = lambda text: text.upper()
# print(uppercase("hello world"))

# def digit(nu):
#     if nu < 10:
#         return nu
#     return digit(nu // 10)
# print(digit(5837))  

# count=0
# def num(k):
#     global count
#     if k==0:
#         return 
#     n=k%10
#     if n%5==0 and n !=0:
#         count+=1
#     num(k//10)
# num(52525)
# print(count)

# def digit(nu):
#     if nu < 10:
#         return nu
#     return digit(nu // 10)
# print(digit(5837))  


# words = "Python"
# result = sorted(words, key=lambda word: len(word))
# print(result)

# numbers = [23, 15, 42, 31, 18]
# result = sorted(numbers, key=lambda n: n % 10)
# print(result)

# numbers = [23, 15, 42, 31, 18]
# result = sorted(numbers, key=lambda n: n / 10)
# print(result)

# words = ["apple", "banana", "cat", "dog"]
# result = sorted(words, key=lambda word: word[1])
# print(result)

# last = lambda text: text[-1]
# print(last("python"))

# last = lambda text: text[-1]
# print(last("Coding"))

# final_price = lambda price, discount: price - (price * discount / 100)
# print(final_price(1000, 10))

# price = lambda a, b: a - (a * b / 100)
# print(price(1000, 10))

# import math
# print(math.sqrt(100))
# print(math.pow(2, 3))
# print(math.factorial(5))
# print(math.ceil(4.1))
# print(math.floor(4.1))

# import random
# print(random.random())

# import datetime
# today = datetime.datetime.now()
# print(today)

# import datetime
# today = datetime.datetime.now()
# print(today)

# import calendar
# print(calendar.month(2027, 6))


# n = [10, 20, 30]
# n.append(40)
# n.insert(1, "banana")
# n.extend([40, 50])
# n.remove(10)
# last_value = n.pop()
# print(last_value)
# print(n)

# n = [10, 20, 30, 40]
# n = n[:1] + n[2:]
# print(n)  

# n = [30, 10, 20, 10]
# print(n.count(10))  
# print(n.index(20))      

# n.sort()
# print(n)         

# n.reverse()
# print(n)            


# numbers = [10, 20, 30, 40, 50]
# print(numbers[1:4])
# print(numbers)  

   
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
    
# ]
# for j in range(len(matrix)):
#     for i in range(len(matrix[j])):
#         print(matrix[i][j], end=" ")
#     print()

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9],
#     [10, 11, 12]
# ]  
# for j in range(len(matrix[0])):
#     for i in range(len(matrix)):
#         print(matrix[i][j], end=" ")
#     print()



# matrix = [
#     [1, 2, 3],
#     [4, 5, 6]
# ]
# for row in matrix:
#     print(sum(row))



# a = [
#     [1, 2],
#     [3, 4]
# ]

# b = [
#     [5, 6],
#     [7, 8]
# ]

# for i in range(2):
#     for j in range(2):
#         print(a[i][j] + b[i][j], end=" ")
#     print()



# matrix = [
#     [1, 2],
#     [3, 4]
# ]

# total = 0

# for i in range(len(matrix)):
#     for j in range(len(matrix[i])):
#         total += matrix[i][j]

# print("Total => ", total)


# n = (10, 20, 30)
# n[0] = 100 
# print(n)

# row = int(input("Enter Your Row => "))
# col = int(input("Enter Your Col => "))
# matrix = []
# for i in range(row):
#     lest = []
#     for j in range(col):
#         El = int(input("Enter Your EL => "))
#         lest.append(El)
#     matrix.append(lest)
# for i in range(row):
#     for j in range(col):
#         print(matrix[i][j], end=" ")
#     print()
# for i in range(row):
#     row_sum = 0
#     for j in range(col):
#         row_sum = row_sum + matrix[i][j]
#     print("Row", i + 1, "ka sum => ", row_sum)


# n = {10, 20, 30, 40}
# n.remove(10)  
# print(n)

# a = {1, 2, 3, 4}
# b = {2, 3, 5}
# c = {3, 4, 6}
# result = (a & b) | (b & c) | (a & c)
# result = result - (a & b & c)
# print(result)

# name = dict(name="Prakash", city="Pune")
# print(name["city"])

# pr = dict(item="Pen", price="10")
# pr["price"] = 15
# print(pr)

# cu = dict(name="Mina")
# cu["course"] = "python"
# print(cu)

# co = dict(red="#f00", green="#0f0", blue="#00f")
# co.pop("green")
# print(co)

# data = {'name': 'Arun', 'age': 20}
# key = 'city'
# print(data.get(key, 'Unknown'))


# let = {}
# d = dict()
# data = dict(name="Prakash", age=18)
# data["name"] = "Dev"
# print(data)
# print(data.get("age", "name=Prakash"))
# print(let)
# print(d)


# p = {"name":"Dev","age":18,1:"hi"}
# p.update({"course":["python",{"marks":92}]})
# print(p["course"][1]["marks"])
# print(p["course"][1])
# print(p["course"][0])


# p = {"name":"Dev","age":18,1:"hi",2:"h"}
# print(p.pop("age"))
# print(p.popitem())
# del p["name"]
# print(p)
# p.clear()
# print(p)

# sum=0
# p = {"book":120, "pen":15, "bag":500}
# for value in p.values():
#     sum+=value
# print(sum)

# a = {'a': 1, 'b': 2}
# b = {'b': 5, 'c': 3}
# a.update(b)
# print(a)

# words = "apple pear apple mango pear apple".split()
# word_counts = {}
# for word in words:
#     word_counts[word] = word_counts.get(word, 0) + 1
# print(word_counts)

# scores = {"Asha": 82, "Ravi": 95, "Mina": 88}
# top_student = max(scores, key=scores.get)
# print(top_student, scores[top_student])

# data = {'name': 'Arun', 'age': 20}
# print(data.get("city", 'Unknown'))


# name = "naman"
# rev = ""
# i = len(name) - 1
# while i >= 0:
#     rev = rev + name[i]
#     i = i - 1

# if name == rev:
#     print("Palindrome")
# else:
#     print("Not Palindrome")


# a = ["apple","pear","apple","mango","pear","apple"]
# b = a.count("apple")
# c = a.count("pear")
# d = a.count("mango")
# e = {"apple":f"{b}", "pear":f"c", "mango":f"{d}"}
# print(e)


# students = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
# max = 0
# name = ""
# for i in students:
#     if students[i] > max:
#         max = students[i]
#         name = i
# print(name, max)


# students = {'Asha': {'Math': 90, 'Science': 85},'Ravi': {'Math': 78, 'Science': 92}}
# print(students["Ravi"]["Science"])

# students = {'Asha': 101,'Ravi': 102,'Mina': 103}
# m = {}
# for name, id in students.items():
#     m[id] = name
# print(m)


# products = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# min = 60
# for i in products:
#     if products[i] >= min:
#         print(i)

# n = int(input("Enter number => "))
# count = 0
# for i in range(1, n + 1):
#     if n % i == 0:
#         count = count + 1
# if count == 2:
#     print("Prime Number")
# else:
#     print("Not Prime Number")


# s = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# m = {}
# for key, value in s.items():
#     for value in value:
#         if value not in m:
#             m[value] = []
#         m[value].append(key)
# for value in sorted(m):
#     print(f"{value}: {', '.join(m[value])}")


# s = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# m = {}
# for key, value in s.items():
#     for name in value:
#         if name not in m:
#             m[name] = []
#         m[name].append(key)
# for name, value in sorted(m.items()):
#      print(f"{name}: {', '.join(value)}")

# n = int(input("Enter Your Number => ")) 
# sum = 0
# for i in range(n+1):
#     sum = sum + i
# print(sum)

# n = int(input("Enter Your Number => "))
# for i in range(1, n+1):
#     print(n, "*", i, "=>", n*i)

# n = int(input("Enter Your Number => "))
# sum = 1
# for i in range(1, n+1):
#     sum = sum * i
# print(sum)

# a = [10, 50, 20, 80, 30]
# l = a[0]
# for i in a:
#     if i > l:
#         l = i
# print("L => ", l)

# name = "Dev Prakash"
# r = ""
# for i in name:
#     r = i + r
# print(r)

# name = "Kamdhenu Nagaur Dev Prakash"
# n = input("Enter Your String => ")
# c = 0
# for i in n:
#     if i in "aeiou":
#         c += 1
# print("The Total => ",c)

# n = int(input("Enter Your Number => "))
# c = 0
# for i in range(1, n+1):
#     if n % i == 0:
#         c += 1
# if c == 2:
#     print("Prime Number")
# else:
#     print("Not Prime Number")

# def digit(nu):
#     if nu < 10:
#         return nu
#     return digit(nu // 10)
# print(digit(5837))  

# add = lambda a: a ** a
# print(add(3))

# def Number(n):
#     c = 0
#     for i in range(1, n+1):
#         if n % i == 0:
#             c += 1
#     if c == 2:
#         print("Prime Number")
#     else:
#         print("Not Prime Number")
# Number(7)

# for i in range(1,6):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# for i in range(1, 6):
#     for j in range(1, i+1):
#         print(j, end=" ")
# #     print()

# def two_sum(nums, target):
#     seen = {}

#     for index, number in enumerate(nums):
#         complement = target - number
#         if complement in seen:
#             return [seen[complement], index]
#         seen[number] = index


# if __name__ == "__main__":
#     print(two_sum([2, 7, 11, 15], 9))
#     print(two_sum([3, 2, 4], 6))
#     print(two_sum([3, 3], 6))


# numbers = [1, 2, 3, 4]

# total = 0

# for num in numbers:
#     total += num

# with open("report.txt", "w") as file:
#     file.write("Total: " + str(total))

# print(total)


# import csv
# with open('dev.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     dict = {}
#     for row in reader:
#         dict[row['name']] = int(row['marks'])
#     print(dict)


# def two_sum(nums, target):
#     seen = {}

#     for index, number in enumerate(nums):
#         complement = target - number
#         if complement in seen:
#             return [seen[complement], index]
#         seen[number] = index


# if __name__ == "__main__":
#     print(two_sum([2, 7, 11, 15], 9))
#     print(two_sum([3, 2, 4], 6))
#     print(two_sum([3, 3], 6))

# n = int(input("Enter Your Number => "))
# a = 0
# b = 1
# for i in range(n): 
#     print(a, end=" ")
#     a,b = b,a+b

# try:
#     n1 = int(input("Enter a number: "))
#     n2 = int(input("Enter a number: "))

#     print(n1 * 2)
#     print(n2 **2)


# except ValueError:
#     print("Please enter a valid integer.")
# print("Program finished")


# import calendar
# print(calendar.month(2026, 12))

# try:
#     n1 = int(input("Enter a number: "))
#     n = int(input("Enter Your Number => "))
#     result = n1 + n
#     a = n1 + n / 2

# except ValueError:
#     print("Invalid input")
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# else:
#     print("Result:", result)
#     print("A => ",a)
# finally:
#     print("Finished")

# s = {"name":"Prakash Dev","roll_no":112603,"course":"B.Tach","city":"Nagaur"}
# print(s.keys()) 
# print(s.values())

# c = {"India":"New Delhi","USA":"Washington, D.C.","Japan":"Tokyo","China":"Beijing","Russia":"Moscow"}
# for i, j in c.items():
#     print(f"The capital of {i} is New {j}.")


# book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}
# print(book.get("author"))
# print(book.get("price","Not Available."))


# cart = {"Apple": 3,"Banana": 5,"Milk": 2,"Bread": 1}
# print(cart)
# cart.clear()
# print(cart)

# m = {"Python":99,"Html":80,"CSS":85,"JS":79,"Figma":90}
# values = list(m.values())
# total = sum(values)
# average = total / len(values)

# print("Total :- ", total)
# print("Average :- ", average)
# print("Highest :- ", max(values))
# print("Lowest :- ", min(values))

# p = {"Pen": 10,"Notebook": 50,"Bag": 700,"Bottle": 250}
# key = input("Enter Your Key => ")
# print(p.get(key,"Not Found"))

# f = {"Apple": 120, "Banana": 50, "Mango": 90}
# key = input("Enter Your Key => ")
# print(f.get(key,"Fruit Not Found"))

# e = {"Asha": 45000,"Ravi": 38000,"Neha": 52000,"Arjun": 40000,"Priya": 61000}
# c = 0
# for name, salary in e.items():
#     if salary > 40000:
#         print(name, salary)
#         c = c + 1
# print("Count :- ", c)

# n = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}
# for key, value in n.items():
#     if value % 2 == 0:
#         print("Odd keys :- ",(key,value))
#     else:
#         print("Even keys :- ",(key,value))

# 
# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
# t = 0
# for product, price in price.items():
#     r = price * quantity_sold[product]
#     print(product)
#     print("revenue :- ", r)
#     t += r
# print("Total revenue :- ", t)

# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }

# for name, marks in students.items():
#     print(name)
#     for subject, score in marks.items():
#         print(subject, ":-", score)

#     total = sum(marks.values())
#     p = total / 3
#     print("Total :- ", total)
#     print(f"Percentage :- {p:.2f}%")
#     print("====================================")

# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }

# t = {}
# h = 0
# for name, marks in students.items():
#     t = sum(marks.values())
#     if t > h:
#         h = t
#         t = name
# print("Topper :- ", t)
# print("Total marks :- ", h)

# products = {"Pen": 15,"Notebook": 6,"Pencil": 25,"Eraser": 4,"Marker": 9}
# t = 0
# for i,j in products.items():
#     t += j
#     if j>10:
#         print(i,":",j)
# print("total_product :- ",t)

# text = input("Enter Your Letters :- ")
# c = 0
# for ch in text:
#     if ch.isalpha():
#         c = c + 1
# print("Letters :- ", c)

# text = input("Enter Your Text :- ")
# d = 0
# s = 0
# for ch in text:
#     if ch.isdigit():
#         d += 1
#     elif ch == " ":
#         s += 1
# print("Digits :- ", d)
# print("Spaces :- ", s)

# text = input("Enter Your Text :- ")
# c = 0
# for chr in text:
#     if chr == "a":
#         c = c + 1
# print("Count a :- ", c)

# text = input("Enter Your Text :- ")
# c = 0
# for chr in text:
#     if chr in "AUEIO":
#         c = c + 1
# print("Vowels :- ", c)

# text = input("Enter Your Text :- ")
# u = 0
# l = 0
# for ch in text:
#     if ch.isupper():
#         u = u + 1
#     elif ch.islower():
#         l = l + 1
# print("Uppercase :- ", u)
# print("Lowercase :- ", l)

# text = input("Enter Your Text :- ")
# v = 0
# c = 0
# for ch in text:
#     if ch.lower() in "aeiou":
#         v = v + 1
#     elif ch.isalpha():
#         c = c + 1
# print("Vowels :- ", v)
# print("Consonants :- ", c)

# text = input("Enter Your Text :- ")
# u = 0
# l = 0
# for ch in text:
#     if ch.isupper():
#         u = u + 1
#     elif ch.islower():
#         l = l + 1
# print("Uppercase :- ", u)
# print("Lowercase :- ", l)

# t = 0
# b = []
# for i in range(1,5):
#     s = int(input("Enter Your sales :- "))
#     b.append(s)
# print(b)
# for i in b:
#     t += i
# print("Total = ", t)


# e = 0
# o = 0
# b = []
# for i in range(1, 7):
#     s = int(input("Enter Your sales: "))
#     b.append(s)
# print(b)
# for i in b:
#     if i % 2 == 0:
#         e += 1
#     else:
#         o += 1
# print("Even =", e)
# print("Odd =", o)

# t = 0
# b = []
# for i in range(1, 7):
#     s = int(input("Enter Your sales: "))
#     b.append(s)
# print(b)
# for i in b:
#     if i == 4:
#         t += 1
# print("Count =", t)

# m = 0
# d = 0
# b = []
# for i in range(1, 7):
#     s = int(input("Enter Your sales: "))
#     b.append(s)
# print(b)
# for i in b:
#     c = b.count(i)
#     if c > d:
#         d = c
#         m = i
# print("Most visitors =", m)
# print("Days =", d)

# t = 0
# b = []
# for i in range(1, 6):
#     s = int(input("Enter Your sales: "))
#     b.append(s)
# print(b)
# m = 0
# for i in b:
#     if i > m:
#         m = i
#         t += 1
# print("Longest jump =", m)
# print("Count =", t)

# c = 0
# b = set()
# for i in range(1, 6):
#     s = str(input("Enter Your sales: "))
#     b.add(s)
# print(b)
# for i in b:
#         c += 1
# print("cities =",c)

# b = set()
# for i in range(1, 5):
#     s = int(input("Enter Your sales :- "))
#     b.add(s)
# print(b)
# m = int(input("Enter Your Value :- "))
# if m in b:
#     print("Booked")

# b = set()
# c = 0
# for i in range(1, 8):
#     s = int(input("Enter Barcode :- "))
#     b.add(s)
# print(b)
# for i in b:
#     c += 1
# print("Readers =", c)

# b = set()
# for i in range(1, 5):
#     s = int(input("Enter Your set :- "))
#     b.add(s)
# print(b)
# p = int(input("Enter Your Value :- "))
# if p in b:
#     print("Not Pending")
# else:
#     print("Pending")

# b = {}
# for i in range(1,4):
#     k = str(input("Enter You Key :- "))
#     v = int(input("Enter Your Value :- "))
#     b[k] = v
# print(b)
# n = input("Enter Your Name :- ")
# if n in b:
#     print(b[n])

# b = {}
# for i in range(1,4):
#     k = str(input("Enter You Key :- "))
#     v = int(input("Enter Your Value :- "))
#     b[k] = v
# print(b)
# n = input("Enter Your Name :- ")
# if n in b:
#     print(b[n])
# else:
#     print("Not Found")

# b = {}
# for i in range(1,4):
#     k = str(input("Enter You Key :- "))
#     v = int(input("Enter Your Value :- "))
#     b[k] = v
# print(b)
# n = input("Enter Your Name :- ")
# v = int(input("Enter Your Number :- "))
# if n in b:
#     s = (b[n])
#     print("pencil =",s+v)

# b = {}
# for i in range(1, 7):
#     v = input("Enter Your Name :- ")
#     if v in b:
#         b[v] += 1
#     else:
#         b[v] = 1
# print(b)
# for i in b:
#     print(i, "=", b[i])

# b = {}
# for i in range(1, 7):
#     v = input("Enter Name :- ")
#     if v in b:
#         b[v] += 1
#     else:
#         b[v] = 1
# n = input("Enter Your Name :- ")
# if n in b:
#     print("Votes =", b[n])

# b = ()
# for i in range(1, 5):
#     v = input("Enter Your Number :- ")
#     b = b + (v,)
# print(b)
# print("First =", b[0])
# print("Last =", b[-1])

# b = ()
# for i in range(1, 4):
#     v = input("Enter Your Number :- ")
#     b = b + (v,)
# print(b)
# print("Day =", b[0])
# print("Month =", b[1])
# print("Year =", b[-1])

# b = ()
# for i in range(1, 2):
#     d = input("Enter Your Day :- ")
#     m = input("Enter Your Month :- ")
#     y = input("Enter Your Year :- ")
#     b = b + (d,) + (m,) + (y,)
# print(b)
# print("Day =", b[0])
# print("Month =", b[1])
# print("Year =", b[-1])

# b = ()
# for i in range(1, 7):
#     v = input("Enter Your Number :- ")
#     b = b + (v,)
# print(b)
# print("Pairs =", b.count("8"))

# b = ()
# for i in range(1, 5):
#     v = input("Enter Your Number :- ")
#     b = b + (v,)
# print(b)
# print("Index =", b.index("40"))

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