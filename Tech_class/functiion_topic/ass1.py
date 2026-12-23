#Write a python program to get a number N from the user. Print all the numbers from 1 to 20 that are divisible by N
def num(x):
    for i in range(1,20+1,+1):
        if i%x==0:
            print(i)
num(4)