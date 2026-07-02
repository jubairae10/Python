#This is my first Python program
print("I like programming in Python!")
print("I like programming in C!")
print('I like programming in C++!')

#Variables = A container for a value (string,integer,float,boolean)
first_name = "Jubair Ahmed Efty"
print(first_name)
print("first_name")
print('first_name')
print("'first_name'")

print(f"My name is {first_name}")#f-string
print(F"My name is {first_name}")#F-string

food="Pizza";
print(f"I like {food}")#f-string


age=23
print(f"I am {age} years old")#f-string

temperature=30.5
print(F"The temperature is {temperature} degrees Celsius")#f-string
#
# 
# print(f"The temperature is {temperature} degrees Celsius")#f-string

flag=False
print(f"The flag is {flag}")#f-string

flag=True

if flag:
    print(f"The temperature is {temperature} degrees Celsius")
else:
    print(f"The temperature is not {temperature} degrees Celsius")

Score=9
if Score>=90:
    print("You got an A grade")
else:
    print("You got a C grade")


#Typecasting = converting one data type to another data type

name = "Jubair Ahmed Efty"
age = 23
height = 5.9
is_student = True

type_1 = type(name)
type_2 = type(age)
type_3 = type(height)
type_4 = type(is_student)

print(type_1)
print(type_2)
print(type_3)
print(type_4)

age+=1

age=float(age)
print(f"My age is {age} years old")#float
print(type(age))

age=int(age)
print(f"My age is {age} years old")#integer
print(type(age))


age=str(age)
print(f"My age is {age} years old")#string
print(type(age))

age+="1"
age+='A'
print(f"My age is {age} years old")#string concatenation
print(type(age))