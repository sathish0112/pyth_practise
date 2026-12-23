
# Problem 4: Extract Odd Numbers
# Given data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Expected Output: [1, 3, 5, 7, 9]
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
ans4 = [el for el in data if el % 2 != 0] # Write your list comprehension here
print("Problem 4:", ans4)
