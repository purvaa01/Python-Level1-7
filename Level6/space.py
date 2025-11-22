str = "hello world! !"
new= ""

for c in str:
    if c != " ":
        new = new + c

print(new)

# replace method:-

s = input("enter a string: ")
print(s.replace(" ", ""))

