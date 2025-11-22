# Que:- Reverse a number using while loop

a = int(input("Enter number"))

print("the number is:",a)
rev = 0
while a > 0:
    dig = a %10
    rev = rev * 10 +dig
    a = a //10
print("the reversed number is:", rev)
