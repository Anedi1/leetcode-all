# 14 Longest Common Prefix
# Language: Python
# First recorded: 2025-08-06 19:19:15 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        result = ""
        count = 0

        for i in range(  min(len(s) for s in strs)  ):

            for j in range(1, len(strs)):
                if strs[0][i] == strs[j][i]:
                    count += 1
            if count == len(strs) - 1:
                result += strs[0][i]
                count = 0
            else:
                return result

        return result
