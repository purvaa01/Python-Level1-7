# Given a list of integers, write a function
# that returns a new list containing only the even numbers.

def even(num):
    even_l= []
    for n in num:
        if n % 2 == 0:
            even_l.append(n)
    return even_l

num = [1,2,3,4,5,6,7,8,9,10]
print(even(num))
