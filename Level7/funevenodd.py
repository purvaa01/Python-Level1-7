# Que:- Function to check even/odd.

def even_odd(lst):
    for n in lst:
        if n % 2 ==0:
            print(n, " is even")
        else:
            print(n," is odd")

even_odd([1,4,5,8,6,10])