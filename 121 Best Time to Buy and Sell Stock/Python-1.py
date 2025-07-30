# 121 Best Time to Buy and Sell Stock
# Language: Python
# First recorded: 2025-07-30 15:12:58 UTC
# Runtime: Not recorded
# Memory: Not recorded

import sys


class Solution:
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """

        tempBuy = sys.maxsize
        tempSell = -sys.maxsize
        posBuy = 0
        posSell = 0
        profit = 0

        for i in range(len(prices)):
            if tempBuy > prices[i]:
                tempBuy = prices[i]
                posBuy = i
            if posBuy > posSell:
                tempSell = 0
            if tempSell < prices[i]:
                tempSell = prices[i]
                posSell = i
            if posBuy < posSell:
                tempProfit = tempSell - tempBuy
                if tempProfit > profit:
                    profit = tempProfit

        return profit
