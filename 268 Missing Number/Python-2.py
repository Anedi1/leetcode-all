# 268 Missing Number
# Language: Python
# First recorded: 2025-11-07 09:27:10 UTC
# Runtime: Not recorded
# Memory: Not recorded

from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        s = set(nums)
        count = 0
        while count in s:
            count += 1
        return count
