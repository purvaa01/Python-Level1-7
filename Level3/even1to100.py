# Que:- Print even numbers between 1–100.
l = []
for i in range(1,100):
    if i % 2 == 0:
        l.append(i)
print("The list of even numbers from 1 to 100:-\n",l)