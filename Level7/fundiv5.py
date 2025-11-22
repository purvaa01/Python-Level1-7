def divisible(numbers):
    list = []
    for i in numbers:
        if i % 5 == 0:
            list.append(i)
    return list

num=[1,2,3,5,45,7,89,90,87,85,25]
print(divisible(num))

