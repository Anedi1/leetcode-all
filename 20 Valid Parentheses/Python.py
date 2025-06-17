# 20 Valid Parentheses
# Language: Python
# First recorded: 2025-06-17 19:09:16 UTC
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []
        closedToOpen = {')' : '(', '}' : '{', ']' : '['}

        for c in s:
            if c in closedToOpen:
                if stack and stack[-1] == closedToOpen[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        return True if not stack else False
