# 42 Trapping Rain Water
# Language: Python
# First recorded: 2025-10-07 18:29:57 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        l, r = 0, len(height) - 1
        leftMax, rightMax = 0, 0
        res = 0

        while l < r:
            if height[l] < height[r]:
                if height[l] >= leftMax:
                    leftMax = height[l]
                else:
                    res += leftMax - height[l]
                l += 1
            else:
                if height[r] >= rightMax:
                    rightMax = height[r]
                else:
                    res += rightMax - height[r]
                r -= 1
        return res
