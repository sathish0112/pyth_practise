sen ="Python is powerful"
new = ""
temp = 0
for i in range(0,len(sen),+1):
    if sen[i] != " ":
        new = new + sen[i]
        temp += 1
    else:
        new = ""
print(new)
        