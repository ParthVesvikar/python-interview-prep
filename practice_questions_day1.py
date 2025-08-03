#Practice question 1:
#Write a Python program that:
#Takes user's name, age, and city
#Prints: "Hi [Name], you're [Age] years old and live in [City]
Name=input("Enter Your name:\n")
Age=int(input("Enter your age:\n"))
City=input("Enter your city name:\n")

print("Hi",Name,"you're",Age,"years old and live in",City,".")

#Practice question 2:
#Write code that:
#Takes 2 numbers as input from user
#Prints their sum, difference, and product

Num_1 = int(input("Enter Number1: "))
Num_2 = int(input("Enter Number2: "))
print("Addition:",Num_1+Num_2,"Subtraction:",Num_1-Num_2,"Product:",Num_1*Num_2)

#Practice question 3:
#Print the type of:
#"123"
#123
#123.0
#True
#None
input_1 = "123"
input_2 = 123
input_3 = 123.0
input_4 = True
input_5 =None
print(f"{type(input_1)}\n{type(input_2)}\n{type(input_3)}\n{type(input_4)}\n{type(input_5)}")