class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l = 0
        r = 0
        tempCount = 0 
        count = 0
        zeros = 0

        for r in range(len(nums)):
            if nums[r] == 0:
                zeros+=1
            
            while zeros > k:
                if nums[l] == 0:
                    zeros-=1
                l+=1
            count = max(count, r-l+1)

        return count