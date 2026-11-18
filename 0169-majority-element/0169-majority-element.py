class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = 0
        val = nums[0]
        for i in range (0, len(nums)):
            if val == nums[i]:
                count += 1
            else:
                count -= 1
            if count == 0:
                val = nums[i]
                count = 1
        return val