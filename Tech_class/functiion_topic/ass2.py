#Write a Python program that takes a positive integer n as input and prints the following number pattern up to n terms:
def num(n):
    for i in range(1,n+1,+1):
        num=i*i
        print(num)
num(7)