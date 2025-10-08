# 1189 Maximum Number of Balloons
# Language: Python
# First recorded: 2025-10-08 11:54:40 UTC
# Runtime: Not recorded
# Memory: Not recorded

from math import floor


class Solution:
    def maxNumberOfBalloons(self, text) -> int:
        """
        :type text: str
        :rtype: int
        """
        bCount,  aCount, lCount, oCount, nCount = 0, 0, 0, 0, 0
        for c in text:
            match c:
                case 'b':
                    bCount += 1
                case 'a':
                    aCount += 1
                case 'l':
                    lCount += 1
                case 'o':
                    oCount += 1
                case'n':
                    nCount += 1
        oCount /= 2
        lCount /= 2

        return floor(min(bCount, aCount, lCount, oCount, nCount))
