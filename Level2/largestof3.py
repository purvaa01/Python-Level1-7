# Find largest of three numbers.
a = int(input("enter first number:"))
b = int(input("enter second number:"))
c = int(input("enter third number:"))

if(a>b>c):
    print(f"{a} is greater than {b},{c}")
elif(b>a>c):
    print(f"{b} is greater than {a},{c}")
else:
    print(f"{c} is greater than {a},{b}")