#Get a number N from the user and count how many numbers between 1 and N are divisible by either 3 or 5.
n=int(input("enter any value:"))
count=0
for i in range(1,n,+1):
    if i%3==0 or i%5==0:
        count=count+1
print(count)  