import math

nums = [23, 56, 97, 89, 40]

# finding the max num in the list of numbers
max_num = -math.inf

for i in range(len(nums)):
    if nums[i] > max_num:
        max_num = nums[i]

print("Largest number is :", max_num)
