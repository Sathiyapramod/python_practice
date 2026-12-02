from typing import List
import math


def max_negative(nums: List[int]) -> int:
    if len(nums) == 0:
        return -1
    else:
        max_neg = -math.inf
        for i in range(0, len(nums), +1):
            if nums[i] < 0:
                if nums[i] > max_neg:
                    max_neg = nums[i]
        print(max_neg)


max_negative([-100, -50, -1, -25])
max_negative([5, -5])
