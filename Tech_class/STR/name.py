def count_space(string):
    s = 0
    for i in range(len(string)-1,0-1,-1):
        if string[i] == " ":
            s += 1
    return s
print(count_space("Python is fun"))