# 338 Counting Bits
# Language: Python
# First recorded: 2025-05-11 10:08:03 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def countBits(self, n):
        """
        :type n: int
        :rtype: List[int]
        """
        array = []
        for i in range(n + 1):
            count = bin(i).count('1')
            array.append(count)

        return array
