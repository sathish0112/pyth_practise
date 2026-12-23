#Write a Python program to get a number N from the User and Print its multiplication table from 1 to 20.
#Print the results that are only even.
def time(n):
    for i in range(1,20+1,+1):
        num=i*n
        if num%2==0:
            print(num)
time(6)