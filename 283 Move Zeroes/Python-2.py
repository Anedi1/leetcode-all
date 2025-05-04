# 283 Move Zeroes
# Language: Python
# First recorded: 2025-05-04 15:50:17 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        pos = 0
        for num in nums:
            if num != 0:
                nums[pos] = num
                pos += 1

        for i in range(pos, len(nums)):
            nums[i] = 0
