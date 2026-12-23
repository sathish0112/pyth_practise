'''
[100, 200, 50]  => 350
[45, 60, 30, 15] => 150

'''
#nums = [100,200,50]
nums = [45,60,30,15]

total = 0

for i in range(0,len(nums),+1):
    total = total + nums[i]

print(total)


nums = [12, 25, 8, 45, 65]

l =len(nums)
print("The length is ",l)

for j in range(l - 1, 0-1, -1):
    print(nums[j])
	
nums = [12, 25, 8, 45, 65]

l =len(nums)
print("The length is ",l)

for i in range(0, len(nums) , +1):
    print(nums[i])