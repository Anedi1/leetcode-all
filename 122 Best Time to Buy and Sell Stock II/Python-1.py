# 122 Best Time to Buy and Sell Stock II
# Language: Python
# First recorded: 2025-09-03 13:56:32 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        tmp = 0
        total = 0
        for i in range(0, len(prices)):
            if prices[i] < prices[tmp]:
                tmp = i
            elif i != 0 and prices[i] > prices[tmp]:
                print(str(prices[tmp]) + ", " + str(prices[i]))
                total += prices[i] - prices[tmp]
                tmp = i

        return total
