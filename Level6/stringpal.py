str = input("enter a string to check :")

rev=""

for c in str:
    rev = c + rev

if str == rev:
    print("it's a palindrome")
else:
    print("it's not a palindrome")