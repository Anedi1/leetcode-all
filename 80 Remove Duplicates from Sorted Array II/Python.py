# 80 Remove Duplicates from Sorted Array II
# Language: Python
# First recorded: 2026-11-18 14:21:43 UTC
# Runtime: 3 ms (beats 54.99%)
# Memory: 21 MB (beats 46.78%)

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        l = 0

        for r in range(len(nums)):

            if l < 2 or nums[r] != nums[l - 2]:
                nums[l] = nums[r]
                l += 1

        return l
