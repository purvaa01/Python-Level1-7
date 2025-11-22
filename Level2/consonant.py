# Que:-Check if a character is a vowel or consonant.

str = input("enter a character: ")

str = str[0]

if str in 'aeiouAEIOU':
    print("charcter is a vowel")
else:
    print("the character is a consonant")