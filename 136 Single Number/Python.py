# 136 Single Number
# Language: Python
# First recorded: 2025-05-08 19:19:08 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        result = 0
        for num in nums:
            result ^= num

        return result
