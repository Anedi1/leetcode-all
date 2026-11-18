# 189 Rotate Array
# Language: Python
# First recorded: 2026-11-18 15:11:21 UTC
# Runtime: 124 ms (beats 47.83%)
# Memory: 35 MB (beats 74.9%)

class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        nums2 = nums.copy()
        k %= len(nums)
        k = (len(nums) - k) % len(nums)

        for i in range(len(nums)):
            nums[i] = nums2[k]
            k += 1
            if k == len(nums):
                k = 0
