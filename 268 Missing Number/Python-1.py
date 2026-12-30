# 268 Missing Number
# Language: Python
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s = set(nums)
        count = 0
        while count in s:
            count += 1
        return count
