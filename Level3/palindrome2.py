#Que:- Check if a number is palindrome (without functions).

a = int(input("Enter number"))
og = a
print("the number is:",a)
rev = 0
while a > 0:
    dig = a %10
    rev = rev * 10 +dig
    a = a //10

if (og == rev):
    print("It's a pallindrome")
else:
    print("not palindrome")