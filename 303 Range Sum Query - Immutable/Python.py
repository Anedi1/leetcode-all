# 303 Range Sum Query - Immutable
# Language: Python
# First recorded: 2025-05-18 10:49:16 UTC
# Runtime: Not recorded
# Memory: Not recorded

class NumArray:

    def __init__(self, nums):
        """
        :type nums: List[int]
        """
        self.nums = nums

    def sumRange(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: int
        """

        return sum(self.nums[left:right + 1])

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
