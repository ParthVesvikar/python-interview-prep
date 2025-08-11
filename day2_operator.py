#Take number from User:
a=int(input("Enter first number:\n"))
b=int(input("Enter second number:\n"))

#Arithmatic Operations:
print("Sum:",a+b)
print("Difference:",a-b)
print("Product:",a*b)
print("Floor",a//b)
print("Modulus",a%b)

#Comparison
if a > b:
    print(f"{a} is greater than {b}")
elif a < b:
    print(f"{b} is greater than {a}")
else:
    print("Both numbers are equal.")

#Logc chech for even numbers:
both_even = (a%2 == 0) and (b % 2 == 0)
both_odd = (a%2 !=0)and (b%2 !=0)

print("Both are even?",both_even)
print("Both are odd?",both_odd)