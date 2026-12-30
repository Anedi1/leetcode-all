class Solution:
    def maxArea(self, height: list[int]) -> int:
        l, r = 0, len(height)-1
        score = 0
        while l < r:
            cur = min(height[l], height[r]) * (r-l)
            if cur > score:
                score = cur
            if height[l] > height[r]:
                r-=1
            else:
                l+=1
        return score
            
            
