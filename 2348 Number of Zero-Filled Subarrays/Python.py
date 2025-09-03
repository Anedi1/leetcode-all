# 2348 Number of Zero-Filled Subarrays
# Language: Python
# First recorded: 2025-09-03 14:57:18 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def zeroFilledSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = 0
        total = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                count += 1
                total += count
            else:
                count = 0

        return total
