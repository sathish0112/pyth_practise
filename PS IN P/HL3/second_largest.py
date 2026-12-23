import  math
nums = [-5, -2, -10, 0]
first = nums[0]
second = -math.inf
for i in range(1,len(nums),+1):
    if nums[i]>first:
        second = first
        first = nums[i]
    if nums[i]>second and nums[i] != first:
        second = nums[i]
if second == -math.inf:
    print("no second largest ")
else:
    print(second)