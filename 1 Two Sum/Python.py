# 1 Two Sum
# Language: Python
# First recorded: 2025-10-30 10:13:09 UTC
# Runtime: Not recorded
# Memory: Not recorded

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in seen:
                return [seen[diff], i]
            else:
                seen[nums[i]] = i
