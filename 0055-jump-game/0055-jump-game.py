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