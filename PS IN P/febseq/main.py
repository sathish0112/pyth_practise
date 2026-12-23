
t=int(input())
n_2 = -1
n_1 = 1
n = 0
for i in range(0,t,+1):
    n = n_2 + n_1
    n_2 = n_1
    n_1 = n
    print(n,end = " ")

a = int(input())
fact = 1
for i in  range(a,1,-1):
    fact = fact * i
print(fact)