# 151 Reverse Words in a String
# Language: Python
# First recorded: 2026-12-28 15:19:14 UTC
# Runtime: 2 ms (beats 24.64%)
# Memory: 19.3 MB (beats 37.81%)

class Solution:
    def reverseWords(self, s: str) -> str:
        stack = []
        temp = ""

        for i in range(len(s)):
            if s[i] != " ":
                temp += s[i]
            elif temp:
                stack.append(temp)
                temp = ""

        if temp:
            stack.append(temp)

        return " ".join(stack[::-1])
