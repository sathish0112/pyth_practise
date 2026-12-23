#1. Write a Python program to print numbers from 1 to 25.
#Skip all numbers that are multiples of 4
for i in range(1,25+1,+1):
    if i%4==0:
        continue
    print(i)