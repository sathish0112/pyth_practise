result = 1
def calculate_square(x):
    global result
    result = x * x
    print(result)

calculate_square(8)
print("result is",result)