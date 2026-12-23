marks=[88,92,89,77,95]
final=" "
for i in range(0,4+1,+1):
    final=final+str(marks[i])+ " "
print(final)

n=int(input())
total=0
for i in range(1,n+1,+1):
    mark=(int(input()))
    while mark<0:
        mark=int(input())
    total=total+mark
print(total) 