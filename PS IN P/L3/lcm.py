def l_c_m(num1,num2):
    if num1>num2:
        max_num=num1
    else:
        max_num=num2

    while True:
        if max_num%num1==0 and max_num%num2==0:
            return max_num
        max_num+=1

num1=int(input("enter the num1: "))
num2=int(input("enter the num2: "))
print(l_c_m(num1,num2))