ratings_1 = [5,3,4,5,2,5]
count = 0
for i in range(0,len(ratings_1),+1):
    if ratings_1[i]>=5 :
        count = count + 1
print(count)