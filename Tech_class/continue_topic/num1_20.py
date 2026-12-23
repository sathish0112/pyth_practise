#Write a Python program to print numbers from 1 to 20. Get a number from user and stop the loop when you reach that number
n=int(input("enter any value:"))
for i in range(1,20+1,+1):
    if i<=n:
        print(i)