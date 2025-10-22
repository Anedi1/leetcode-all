# 151 Reverse Words in a String
# Language: Python
# First recorded: 2025-10-22 14:14:11 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def reverseWords(self, s: str) -> str:
        pad = " "
        res = []
        j = len(s) - 1
        first = True
        while j >= 0:
            while j >= 0 and s[j] == ' ':
                j -= 1
            if j < 0:
                break
            i = j
            while i >= 0 and s[i] != ' ':
                i -= 1
            res.append(s[i + 1:j + 1])
            j = i - 1
        return ' '.join(res)
