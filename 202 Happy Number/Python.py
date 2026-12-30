# 202 Happy Number
# Language: Python
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """

        visited = set()

        while n != 1:
            if n in visited:
                return False
            visited.add(n)
            n = sum(int(digit) ** 2 for digit in str(n))

        return True
