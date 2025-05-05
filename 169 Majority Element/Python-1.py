# 169 Majority Element
# Language: Python
# First recorded: 2025-05-05 12:58:06 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        value = nums[0]
        count = 0
        for num in nums:
            if (count == 0):
                value = num
            if (num == value):
                count += 1
            else:
                count -= 1
        return value
