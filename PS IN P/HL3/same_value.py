list1=[1, 2, 3, 4]
list2 =[1, 5, 3, 8]
list3=[]
for i in range(0,len(list1),+1):
    if list1[i] == list2[i]:
        list3.append(list1[i])
print(list3)