#Using a for loop, print all the numbers between A and B that are perfect squares.
a=int(input("enter A value:"))
b=int(input("enter B value:"))
for i in range(a,b,+1):
     s = i * i
     if s <= b:
        print(s)
     
   
  