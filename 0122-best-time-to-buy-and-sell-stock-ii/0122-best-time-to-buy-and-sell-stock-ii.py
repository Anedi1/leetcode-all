class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l, r = 0, 1
        val = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                val += prices[r] - prices[l]
                l+=1
                r+=1
            else:
                l = r
                r+=1
        return val