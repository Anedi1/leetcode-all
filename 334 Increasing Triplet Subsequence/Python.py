# 334 Increasing Triplet Subsequence
# Language: Python
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def increasingTriplet(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """

        tempI = sys.maxint
        tempJ = sys.maxint

        for num in nums:
            if tempI > num:
                tempI = num
            elif tempJ > num and num > tempI:
                tempJ = num
            elif num > tempJ:
                return True

        return False
