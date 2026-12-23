
# Problem 6: Filter Positive Numbers (Keep numbers >= 0)
# Given temperatures = [-5, 10, -2, 0, 15, -8, 22]
# Expected Output: [10, 0, 15, 22]
temperatures = [-5, 10, -2, 0, 15, -8, 22]
ans6 = [el for el in temperatures if el >= 0]
 # Write your list comprehension here
print("Problem 6:", ans6)
# sorting the numbers
ans6.sort()
print(ans6)