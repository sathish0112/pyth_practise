#Write a Python program to print numbers from 1 to 15, but skip all numbers that are divisible by 3.
for i in range(1,15+1,1):
    if i%3==0:
        continue
    print(i)

        