# 392 Is Subsequence
# Language: Python
# First recorded: 2025-05-07 20:33:08 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        j = 0
        count = 0
        if len(s) == 0: return True
        for i in range(len(t)):
            if  j < len(s) and s[j] == t[i]:
                j += 1

        if len(s) != j:
            for i in range(j, len(s)):
                for k in range(len(t)):
                    if s[i] == t[k]:
                        count += 1
        else:
            return True

        if j != 0 and count == 0:
            return True
        else:
            return False
