a = int(input("enter a number:"))
og = a
sum = 0
length = len(str(a))

while a > 0:
    digit = a % 10
    x = digit ** length
    sum = sum + x
    a = a // 10
if(sum == og):
    print("is armstrong",sum)
else:
    print("not armstrong",sum)