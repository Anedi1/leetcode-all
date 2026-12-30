class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """ 
        if len(nums) == 1:
            return nums
        l = 0
        r = 1
        temp = 0
        while r < len(nums):
            if nums[l] == 0 and nums[r] != 0:
                nums[l] = nums[r]
                nums[r] = 0
                l+=1
            if nums[l] != 0:
                l+=1
            r+=1
            