#Que:-  Simple calculator using if-elif.
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))

print("enter a choice:1.sum\n 2.diff \n 3.multiply\n 4.division")

ch = input("ente a choice:(1/2/3/4): ")
if ch == '1':
    print(f"the sum is:",a+b)
elif ch == '2':
    print(f"the difference is:",a-b)
elif ch == '3':
    print(f"the multiplication is:",a*b)
elif ch == '4':
    if b != 0:
        print("the div is:",a/b)
    else:
        print("Error! division by zero not allowed")
else:
    print("Invalid input")


