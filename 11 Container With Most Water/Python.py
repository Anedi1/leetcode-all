# 11 Container With Most Water
# Language: Python
# First recorded: 2025-09-17 15:15:58 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """

        i, j = 0, len(height) - 1
        temp = 0
        while (i < j):
            if (min(height[i], height[j])) * (j - i) > temp:
                temp = (min(height[i], height[j])) * (j - i)
            if height[i] > height[j]:
                j -= 1
            else:
                i += 1

        return temp
