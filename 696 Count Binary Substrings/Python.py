# 696 Count Binary Substrings
# Language: Python
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        prev = 0
        curr = 1
        count = 0
        for i in range(len(s) - 1):
            if s[i] != s[i + 1]:
                count += min(prev, curr)
                prev = curr
                curr = 1
            else:
                curr += 1
        count += min(prev, curr)
        return count
