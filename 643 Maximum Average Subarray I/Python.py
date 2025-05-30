# 643 Maximum Average Subarray I
# Language: Python
# First recorded: 2025-05-30 12:39:57 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        sumOf = sum(nums[:k])
        max = sumOf
        for i in range(k, len(nums)):
            sumOf = sumOf - nums[i - k] + nums[i]

            if sumOf > max:
                max = sumOf

        return float(max) / k
