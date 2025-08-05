# 125 Valid Palindrome
# Language: Python
# First recorded: 2025-08-05 17:26:55 UTC
# Runtime: Not recorded
# Memory: Not recorded

import re


class Solution:
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
            while l < r and not s[r].isalnum():
                r -= 1

            if s[l].lower() != s[r].lower():
                return False

            l += 1
            r -= 1

        return True
