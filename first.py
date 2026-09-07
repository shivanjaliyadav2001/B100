##how to use print##

print("Hello")
name = "Shivanjali"
sirname = "Yadav"
print("Hello my name is",name,"my sirname is",sirname)

#Arthmetic operator
a = 22
b = 22
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a**b)
print(a%b)

#comparison operator
a = 4
b = 6
print(a == b)  # False
print(a != b)  # True
print(a > b)   # True
print(a < b)   # False
print(a >= b)  # True
print(a <= b)  # False

# logical operator
num1 = 6
num2= 6
print(num1 == num2 and num1 <= num2)
print(num1 == num2 or num1 < num2)
print(not False)
print(not True)

#assignment operator
x = 5
print(x)
x+=4
print(x)
x-=2
print(x)
x*=2
print(x)
x/=2
print(x)
x//=2
print(x)
x%=4
print(x)
x**=3
print(x)


### data structure ###

#1) list:
a = ["apple", "apple", "mango", "kiwi"]
print(a)

#2)Tuple:
numbers = (10, 20, 30)
print(numbers)

#3)set:
numbers = {10, 20, 30}
print(numbers)

#4)Dictionary:
person = {"name":"jalim","age":"23","designation":"data science"}
print(person)

##Conditional statement###
#ex.1
if True:
    print("Hello sir")
else:
    print("fellow sir") ## if we use true then we get the output get True

#ex.2
if False:
    print("Hello sir")
else:
    print("Fellow sir")

#ex.2
a = 4
b = 5
##1.
if a < b:
    print("Hello sir")
else: 
    print("fellow sir")
##2.
if a > b:
    print("Hello sir")
else:
    print("fellow sir")

#ex.3
a = 4
b = 5
##1.
if a < b and True:
   print("Hello sir")
else:
    print("fellow sir")

##2.
if a < b or False:
    print("Hello sir")
else:
    print("Fellow sir")
##3.
if a < b or True:
    print("Hello sir")
else:
    print("fellow sir")
#ex.4
color = "red"
if color == "red":
   print("This is color is red")
else:
    print("This is not any color")
#ex.5
age = 17
if age > 17:
   print("You are eligible for voting")
else:
    print("you are not eligible for voting")

##explicity and implicity
num = "22"
num1 = float(num)
print(type(num1))
print(num1)
num = "23"
num2 = str(type(num2))
print(num2)


  ##ex.5
adhar = False
driving_licence = True
if adhar or driving_licence:
    print("You are eligible for yojna")
else:
    print("You are not eligible for yojna")
##ex.6
age = int(input("Enter your age:"))
if age > 20 and age < 24:
    print("you can join college")
elif age > 24 and age < 40:
    print("you can join job")
elif age > 4 and age < 8:
    print("you can join kg1")
elif age > 8 and age < 20:
    print("rehne do")
else:
    print("not applicable")

##ex.4
marks = float(input("Enter your marks:"))
if marks >= 90 and marks <= 100:
    print("Grade A")
elif marks >= 60 and marks <= 90:
    print("Grade B")
elif marks >= 40 and marks <= 60:
    print("Grade C")
elif marks >= 35 and marks <= 40:
    print("Grade D")
else:
    print("You are in failed in exam")

##day 
day = input("Enter your day:")
if day == "monday":
    print("this is monday")
elif day == "tuesday":
    print("This is tuesday")
elif day == "Wednesday":
    print("This is Wednesday")
else:
    print("either sat or sun")

##lowercase and uppercase

day = input("Enter your day:").upper()
if day == "monday":
    print("this is monday")
elif day == "tuesday":
    print("This is tuesday")
elif day == "Wednesday":
    print("This is Wednesday")
else:
    print("either sat or sun")

##
day = input("Enter your day:").lower()
if day == "monday":
    print("this is monday")
elif day == "tuesday":
    print("This is tuesday")
elif day == "Wednesday":
    print("This is Wednesday")
else:
    print("either sat or sun")

###7/09/2026
###