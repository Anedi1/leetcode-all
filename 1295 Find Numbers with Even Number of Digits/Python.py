# 1295 Find Numbers with Even Number of Digits
# Language: Python
# First recorded: 2026-01-28 11:16:12 UTC
# Runtime: Not recorded
# Memory: Not recorded

from typing import List


class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        count = 0
        for i in range(len(nums)):
            if len(str(nums[i])) % 2 == 0:
                count += 1
        return count
