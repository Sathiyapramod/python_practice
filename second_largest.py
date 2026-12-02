"""
Determine the Second largest Element in the given list of numbers

Input: [-1, -2, -3, -4]
Output: -2
Explanation: The maximum is -1, and the second maximum is -2.
"""

import math

# nums = [-1, -2, -3, -4]
# nums = [94, 23, 55, -12]

nums = [3, 1, 4, 4, 5, 5, 2]

first = nums[0]
second = -math.inf

for i in range(0, len(nums), +1):
    if nums[i] > first:
        second = first
        first = nums[i]
    elif nums[i] > second:
        second = nums[i]

print(second)
