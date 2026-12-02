import math

nums = [23, 56, 97, -89, 40]
min_num = +math.inf

for i in range(0, len(nums), +1):
    if nums[i] < min_num:
        min_num = nums[i]

print(min_num)
