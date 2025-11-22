# Que:- Check if a number is divisible by 5 and 11.

a = int(input("enter a number:"))

if(a%5==0) and (a%11==0):
    print("the number is divisble by both 5 and 11")
else:
    print("the number is not divisible by both 5 and 11")