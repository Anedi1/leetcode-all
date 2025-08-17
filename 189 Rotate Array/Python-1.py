# 189 Rotate Array
# Language: Python
# First recorded: 2025-08-17 17:52:30 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None
        """
        n = len(nums)
        k = k % n

        temp = [0] * n
        for i in range(n):
            temp[(i + k) % n] = nums[i]

        for i in range(n):
            nums[i] = temp[i]
