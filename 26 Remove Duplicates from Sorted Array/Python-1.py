# 26 Remove Duplicates from Sorted Array
# Language: Python
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0

        count = 1

        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                nums[count] = nums[i]
                count += 1

        return count
