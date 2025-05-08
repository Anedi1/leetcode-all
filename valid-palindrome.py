import re

class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        cleaned = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
       
        start = 0
        end = len(cleaned)-1

        while (start <= end):
            if cleaned[start] != cleaned[end]:
                return False
            start += 1
            end -= 1
        return True