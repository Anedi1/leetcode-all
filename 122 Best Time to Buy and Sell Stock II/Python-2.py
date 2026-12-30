# 122 Best Time to Buy and Sell Stock II
# Language: Python
# Runtime: 1 ms (beats 84.71%)
# Memory: 20.3 MB (beats 72.43%)

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l, r = 0, 1
        val = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                val += prices[r] - prices[l]
                l += 1
                r += 1
            else:
                l = r
                r += 1
        return val
