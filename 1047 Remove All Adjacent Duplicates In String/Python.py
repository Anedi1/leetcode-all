# 1047 Remove All Adjacent Duplicates In String
# Language: Python
# Runtime: Not recorded
# Memory: Not recorded

class Solution:
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []

        for c in s:
            if stack and stack[-1] == c:
                stack.pop()
            else:
                stack.append(c)
        return "".join(stack)
