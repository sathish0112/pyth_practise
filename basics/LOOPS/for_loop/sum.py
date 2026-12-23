# Get a number N from the user and find the sum of all numbers between 1 and N that are divisible by both 2 and 3.
n=int(input("enter any value:"))
total=0
for i in range(1,n,+1):
    if i%2==0 and i%3==0:
        total=total+i
print(total)        