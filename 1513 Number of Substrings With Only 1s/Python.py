# 1513 Number of Substrings With Only 1s
# Language: Python
# First recorded: 2025-12-16 18:35:06 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def numSub(self, s: str) -> int:
        count = 0
        res = 0
        for i in range(len(s)):
            if s[i] == '1':
                count += 1
                res += count
            else:
                count = 0
        return res % (10**9 + 7)
