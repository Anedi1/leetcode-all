# 26 Remove Duplicates from Sorted Array
# Language: Python
# Runtime: 0 ms (beats 100%)
# Memory: 20.4 MB (beats 81.28%)

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        j = 0

        for i in range(1, len(nums)):
            if nums[j] != nums[i]:
                j += 1
                nums[j] = nums[i]

        return j + 1
