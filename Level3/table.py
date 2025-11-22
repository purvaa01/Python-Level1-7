# Que:- Print multiplication table of any number.

a = int(input("enter the number to print the table: "))

for i in range(0,10):
    print(f"{a} * {i+1} =",a*(i+1))