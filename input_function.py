name =input("Enter your name: ")
age = input("Enter your age: ")
DOB= input("Enter your date of birth (YYYY): ")
DOB=int(DOB)

print(f"Hello {name}, welcome to the program!")
age+="0"#String concatenation
print(f"You are {age} years old.")


if DOB>=2000:
    print("You are a millennial.")
else:
    print("You are not a millennial.")

cash=float(input("Enter your cash amount: "))
cash+=1000
if cash>=1000:
    print(F"You have enough cash: {cash}")
else:
    print(F"You do not have enough cash: {cash}")