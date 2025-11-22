# Que:- Count how many times a number appears.

num = [1,2,2,3,4,5]
n = int(input("enter the number to be count:"))
count =  0
for a in num:
    if(a==n):
        count=count+1

print("the count is:",count)