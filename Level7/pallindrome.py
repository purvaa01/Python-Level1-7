# Write a program to take a string input from the user
# and print whether it is a palindrome (ignoring casses and spaces)

def is_pal(s):
    s = s.lower()
    return s == s[::-1]

print(is_pal("101"))
print(is_pal("hello"))