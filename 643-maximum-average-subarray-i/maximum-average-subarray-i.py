class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        
        count = float(-inf)
        tempCount = 0
        if len(nums) == 1:
            return nums[0]
        for i in range(len(nums)):
            tempCount += nums[i]
            if i >= k:
                tempCount -= nums[i-k]
            if i >= k-1:   
                count = max(count, tempCount)

        return count / k