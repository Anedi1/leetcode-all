class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        zero = False
        l = 0
        count = 0
        for i in range(len(nums)):
            if zero == False and nums[i] == 0:
                zero = True
           
            elif zero == True and nums[i] == 0:
                while nums[l] == 1:
                    l+=1
                l+=1
            count = max(count, i-l)

        return count
