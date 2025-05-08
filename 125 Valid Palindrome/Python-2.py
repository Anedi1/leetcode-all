# 125 Valid Palindrome
# Language: Python
# First recorded: 2025-05-08 13:43:09 UTC
# Runtime: Not recorded
# Memory: Not recorded

import re


class Solution:
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        cleaned = re.sub(r'[^a-zA-Z0-9]', '', s).lower()

        start = 0
        end = len(cleaned) - 1

        while (start <= end):
            if cleaned[start] != cleaned[end]:
                return False
            start += 1
            end -= 1
        return True
