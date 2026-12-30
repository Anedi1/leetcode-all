# 338 Counting Bits
# Language: Python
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
