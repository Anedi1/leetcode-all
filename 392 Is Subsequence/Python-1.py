# 392 Is Subsequence
# Language: Python
# First recorded: 2025-08-05 17:14:08 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """

        l, r = 0, 0
        if len(s) == 0:
            return True
        if len(t) == 0:
            return False
        for r in range(len(t)):
            if s[l] == t[r]:
                l += 1
            if l == len(s) :
                return True

        return False
