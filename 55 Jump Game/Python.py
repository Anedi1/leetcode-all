# 55 Jump Game
# Language: Python
# First recorded: 2026-11-24 17:30:34 UTC
# Runtime: 21 ms (beats 53.79%)
# Memory: 20.3 MB (beats 73.07%)

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        l = 0
        r = 0

        while l <= r:
            r = max(r, l + nums[l])

            if r >= len(nums) - 1:
                return True

            l += 1

        return False
