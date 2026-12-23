# Problem 1: Multiply by 3

# Given numbers = [1, 2, 3, 4, 5]
# Expected Output: [3, 6, 9, 12, 15]
numbers = [1, 2, 3, 4, 5]

ans1 =  [numbers[i]*3 for i in range(0,len(numbers))]
# Write your list comprehension here
print("Problem 1:", ans1)