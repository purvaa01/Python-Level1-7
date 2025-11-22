# Que:- Find sum of elements.

l1 = [1,2,3,5]
print(l1)
# print(type(l1))
# print(l1[0])
# list comprehension:-
# lst = [i for i in range(4)]
# print(lst)

total = 0
for i in l1:
    total = total + i

print("sum of elements: ",total)