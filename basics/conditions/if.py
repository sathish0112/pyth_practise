
marks=int(input("enter your marks :"))
if marks>=85 and marks<=100:
    print("grade is S") 
elif marks>=70 and marks<=84:
    print("grade is A")
elif marks>=55 and marks<=69:
    print("grade is B")
elif marks>=30 and marks<=54:
    print("grade is C")
elif marks>=0 and marks<=29:
    print("grade is D")
else:
    print("invalid marks")