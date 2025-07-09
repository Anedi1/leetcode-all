# 283 Move Zeroes
# Language: Python
# First recorded: 2025-07-09 16:11:49 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        i, j = 0, 0
        while j < len(nums) and i < len(nums):
            if nums[i] == 0:
                while j < len(nums) - 1 and nums[j] == 0:
                    j += 1
                if i < j:
                    tmp = nums[j]
                    nums[j] = nums[i]
                    nums[i] = tmp
            if i >= j:
                j = i
                j += 1
            else:
                i += 1
