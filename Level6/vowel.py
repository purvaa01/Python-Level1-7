str = input("emter a string to be reversed: ")

vowel="aeiouAEIOU"
count = 0
for a in str:
    if a in vowel:
        count+=1

print("the string is: ",str)
print("the count of vowels are: ",count)