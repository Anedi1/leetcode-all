# 2073 Time Needed to Buy Tickets
# Language: Python
# First recorded: 2025-06-27 16:43:46 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def timeRequiredToBuy(self, tickets, k):
        """
        :type tickets: List[int]
        :type k: int
        :rtype: int
        """
        val = 0
        for i in range(len(tickets)):
            if i <= k:
                val += min(tickets[i], tickets[k])
            else:
                val += min(tickets[i], tickets[k] - 1)
        return val
