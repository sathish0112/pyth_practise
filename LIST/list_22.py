marks= [88, 92, 83, 94,100]
total=0
for i in range(0,len(marks),+1):
    total=total+marks[i]
print(total/5)

for i in range(0,len(marks),+1):
    if i%2==0:
        print(marks[i])
        