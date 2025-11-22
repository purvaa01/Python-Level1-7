#Que:-  Count uppercase/lowercase letters.

str = input("enter a string: ")

up = 0
lo = 0
for c in str:
    if c.isupper():
        up+=1
    elif c.islower():
         lo+=1
print("upperCases:",up)
print("lowercases:",lo)
