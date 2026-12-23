def find_larger(num1,num2):
    if num1>num2:
        return num1
    elif num2>num1:
        return num2
    else:
        return "both are equal"
print(find_larger(40,89))
print(find_larger(-1,0))
print(find_larger(809,900))
print(find_larger(40,40))
