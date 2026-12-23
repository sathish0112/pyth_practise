nums = [18,21,24,36,42,55,72]
answer = []
count = len(nums)

for i in range(0,count,+1):
    ums = [18,21,24,36,42,55,72]
answer = []
count = len(nums)

for i in range(0,count,+1):
    # extract zeros place and tens place
    left = int(nums[i] / 10)
    right = nums[i] % 10
    total = left + right
    check = nums[i] % total

    if check == 0:
        print(nums[i])
        answer.append(nums[i])
print(answer)

    right = nums[i] % 10
    total = left + right
    check = nums[i] % total

    if check == 0:
        print(nums[i])
        answer.append(nums[i])
print(answer)