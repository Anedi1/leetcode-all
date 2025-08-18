# 238 Product of Array Except Self
# Language: Python
# First recorded: 2025-08-18 18:13:28 UTC
# Runtime: Not recorded
# Memory: Not recorded
# Original submission note: Beats 93.45% (metric unspecified)

class Solution:
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        zero = 0
        answer = 0
        i = 0
        while i < len(nums) and answer == 0:
            if nums[i] != 0:
                answer = nums[i]
            else:
                zero = 1
            i += 1

        if answer == 0:
            return nums

        for i in range(i, len(nums)):
            if nums[i] != 0:
                answer *= nums[i]
            else:
                zero += 1

        if zero == 0:
            for i in range(0, len(nums)):
                nums[i] = answer / nums[i]
        elif zero == 1: #zero is true
            for i in range(0, len(nums)):
                if nums[i] == 0:
                    nums[i] = answer
                elif nums[i] != 0:
                    nums[i] = 0
        elif zero > 1:
            for i in range(0, len(nums)):
                nums[i] = 0

        return nums
