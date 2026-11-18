# 169 Majority Element
# Language: Python
# First recorded: 2026-11-18 14:46:15 UTC
# Runtime: 13 ms (beats 47.08%)
# Memory: 21.4 MB (beats 80.97%)

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = 0
        val = nums[0]
        for i in range(0, len(nums)):
            if val == nums[i]:
                count += 1
            else:
                count -= 1
            if count == 0:
                val = nums[i]
                count = 1
        return val
