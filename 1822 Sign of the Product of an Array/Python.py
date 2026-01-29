# 1822 Sign of the Product of an Array
# Language: Python
# First recorded: 2026-01-29 10:18:04 UTC
# Runtime: Not recorded
# Memory: Not recorded

from typing import List


class Solution:
    def arraySign(self, nums: List[int]) -> int:
        sign = 1
        for num in nums:
            if num == 0:
                return 0
            if num < 0:
                sign *= -1
        return sign
