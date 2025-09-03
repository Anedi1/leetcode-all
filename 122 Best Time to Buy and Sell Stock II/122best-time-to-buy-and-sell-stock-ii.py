class Solution(object):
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