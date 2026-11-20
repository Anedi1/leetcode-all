# 121 Best Time to Buy and Sell Stock
# Language: Python
# First recorded: 2026-11-20 14:32:23 UTC
# Runtime: 70 ms (beats 17.14%)
# Memory: 28.8 MB (beats 12.27%)

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l, r = 0, 1
        val = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                val = max(val, prices[r] - prices[l])
            else:
                l = r

            r += 1

        return val
