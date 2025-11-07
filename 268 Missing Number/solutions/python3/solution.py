class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        s = set(nums)
        count = 0
        while count in s:
            count += 1
        return count
