
nums=int(input("enter your end value:"))
total=0
for i in range(1,nums+1,+1):
    if i%4==0 or i%6==0:
        total=total+i
print(total)
