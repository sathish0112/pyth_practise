
# Problem 2: Convert to Negative Numbers
# Given values = [10, 20, 30, 40]
# Expected Output: [-10, -20, -30, -40]
values = [10, 20, 30, 40]
ans2 =  [el*-1 for el in values]
# Write your list comprehension here
print("Problem 2:", ans2)
ans2 =  [ -el for el in values]
print("Problem 2:", ans2)