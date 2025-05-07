# 121 Best Time to Buy and Sell Stock
# Language: Python
# First recorded: 2025-05-07 17:40:23 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        min_price = sys.maxsize
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            elif price - min_price > max_profit:
                max_profit = price - min_price

        return max_profit
