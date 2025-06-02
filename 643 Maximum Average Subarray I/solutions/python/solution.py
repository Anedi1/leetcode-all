class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        sumOf = sum(nums[:k])
        max = sumOf
        for i in range(k, len(nums)):
            sumOf = sumOf - nums[i - k] + nums[i]

            if sumOf > max:
                max = sumOf

        return float(max) / k