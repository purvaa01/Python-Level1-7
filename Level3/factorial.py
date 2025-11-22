n = int(input("enter a number to be factorial:"))
res = 1
i=1
# using while loop:-
while i<=n:
    res = res * i
    i = i+1
print("the factorial is:",res)

# using for loop:-
for i in range(1, n+1):
    res = res * i
print(res)