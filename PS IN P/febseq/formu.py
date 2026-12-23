'''
n = int(input())
result=1
while n>=1:
    result = result*n
    n = n-2
print(result)
'''
n = int(input())
sum=1
for i in range(n,0,-2):
    sum=sum*i
print(sum)
