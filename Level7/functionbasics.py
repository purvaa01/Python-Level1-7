def calgmean(a, b):
    mean=(a*b)/(a+b)
    print(mean)

def isgreater(a, b):
    if(a>b):
        print("first num is greater", a)
    else:
        print("sec num is greater", b)


a=9
b=18
calgmean(a, b)
isgreater(a, b)

def avg(a, b):
    print("the avg is:",(a+b)/2)

avg(4,9)

# keywords arg
def name(fname, mname, lname="wankhede"):
    print("hello",fname, mname, lname)
name("purva","Sanjay")

# arbitrary argS:
def avg(*numbers):
    print(type(numbers))
    sum=0
    for i in numbers:
        sum = sum + i
    print("avg is:", sum/len(numbers))

avg(5,6,7,1)