# Que:-Remove duplicates from list

nums = [1,2,3,3,2,4,5]
print("list is:",nums)
if len(nums) != len(set(nums)):
    print("duplicate presents")
else:
    print("duplicate not there")


# using loops:
seen = set()
duplicate = []

for n in nums:
    if n in seen:
        duplicate.append(n)
    else:
        seen.add(n)
print("duplicates",duplicate)

#using function:

def dup(l):
    seen = set()
    duplicate=[]

    for i in l:
        if i in seen:
            duplicate.append(i)
        else:
            seen.add(i)
    return duplicate
print(dup(nums))

